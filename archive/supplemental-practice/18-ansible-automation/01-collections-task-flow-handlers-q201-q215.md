# Ansible collections, variables, handlers, and task flow

**Questions Q201–Q215.** These supplemental prompts extend the historical bank without changing its original numbering.

> **Provenance: supplemental practice.** These questions extend the historical Batch 15 bank without changing its original Q141–Q160 wording or numbering.

## Q201. What is an Ansible collection, and how do you manage collections reproducibly?

**Answer**

A collection is a versioned package of Ansible content: namespaced modules, plugins, roles, and sometimes playbooks. For example, `ansible.builtin.template` and `community.general.timezone` are fully qualified collection names (FQCNs).

I would declare required collections in `collections/requirements.yml`, pin reviewed versions, install them in a controlled execution environment, and test them against the supported `ansible-core` and target-platform versions. I would also review the source, dependencies, release notes, and compatibility before upgrading. A collection can contain roles; a role is a reusable layout for tasks, handlers, defaults, variables, templates, and files.

```yaml
# collections/requirements.yml
collections:
  - name: community.general
    version: "APPROVED_VERSION"
```

```bash
ansible-galaxy collection install -r collections/requirements.yml
ansible-doc community.general.timezone
```

Do not rely on an unpinned collection that happens to be installed on one developer's machine. Commit the requirements file and make the execution environment install from that declared set.

## Q202. How do you pass the result of one task to a later task?

**Answer**

Use `register` on the producing task. Ansible makes the result available to later tasks for the same host and play run. Common fields include `stdout`, `rc`, and `changed`; use the field that represents the contract you need.

```yaml
tasks:
  - name: Validate the rendered application configuration
    ansible.builtin.command:
      argv:
        - /usr/local/bin/example
        - --check-config
        - /etc/example/app.yml
    register: config_check
    changed_when: false
    failed_when: config_check.rc != 0

  - name: Report the validation result
    ansible.builtin.debug:
      msg: "{{ config_check.stdout }}"
```

`register` captures a task result; it is not a variable that automatically crosses into a separate playbook process, CI job, or controller. For another process, explicitly publish a validated, non-secret output or artifact and define how the consumer handles missing or invalid data.

## Q203. When would you use `set_fact` instead of `register`, and how do you pass data across hosts?

**Answer**

Use `register` to capture a module's result. Use `set_fact` to derive and assign a host-scoped value that later tasks on that host can use. Both are normally scoped to the current host and play run. Fact persistence across runs requires fact caching and deliberate configuration; `set_fact` is not a secret store.

```yaml
tasks:
  - name: Capture the generated release identifier
    ansible.builtin.command:
      argv: ["/usr/local/bin/release-tool", "current"]
    register: release_result
    changed_when: false

  - name: Normalize a value for later tasks
    ansible.builtin.set_fact:
      release_id: "{{ release_result.stdout | trim }}"

  - name: Use the derived value
    ansible.builtin.debug:
      msg: "Deploying release {{ release_id }}"
```

For a value produced on one host and consumed on another, deliberately read the producer's host variable with `hostvars['producer'].release_id`. Ensure the producer is in inventory and has run successfully before the consumer needs the value. Consider `serial`, delegation, skipped or unreachable hosts, and fact-cache behavior. For cross-run or cross-controller data, use an explicit external store or pipeline artifact instead of relying on incidental execution order.

## Q204. How do Ansible handlers and `notify` work?

**Answer**

A task notifies a handler when it reports a change. Ansible queues the handler and normally runs it at the end of the play. Multiple notifications to the same handler in one play result in one handler run, which is useful for actions such as restarting a service after a configuration update.

```yaml
tasks:
  - name: Install the application configuration
    ansible.builtin.template:
      src: app.yml.j2
      dest: /etc/example/app.yml
      owner: root
      mode: "0640"
    notify: Restart example

handlers:
  - name: Restart example
    ansible.builtin.service:
      name: example
      state: restarted
```

If the template is already correct, it reports no change and does not notify the handler. Prefer state-aware modules so change reporting is meaningful; an inaccurate `changed_when` can cause handlers to run too often or not at all.

## Q205. How do handler ordering, `listen`, `flush_handlers`, and failures affect a rollout?

**Answer**

Handlers run in the order they are defined, not in the order tasks notify them. Use a unique handler name or a `listen` topic when several tasks should trigger the same action. `meta: flush_handlers` runs queued handlers at that point in the play, which is useful when a later task must verify the service after a restart.

```yaml
tasks:
  - name: Install the service configuration
    ansible.builtin.template:
      src: app.yml.j2
      dest: /etc/example/app.yml
    notify: application configuration changed

  - name: Apply pending restart before checking health
    ansible.builtin.meta: flush_handlers

  - name: Verify the service endpoint
    ansible.builtin.uri:
      url: http://127.0.0.1:8080/health
      status_code: 200
      return_content: false

handlers:
  - name: Restart example service
    ansible.builtin.service:
      name: example
      state: restarted
    listen: application configuration changed
```

By default, a later task failure on a host can prevent that host's pending handler from running. `force_handlers` can request handlers run despite ordinary task failures, but it cannot run a handler on a host that is unreachable. Choose that behavior deliberately: restarting after a failed deployment may or may not be safe. For fleet changes, combine handlers with canaries, `serial`, health checks, and an explicit recovery plan.

## Q206. How do you reason about Ansible variable scope and precedence?

**Answer**

Start by identifying where the value is defined and who should be able to override it. Role defaults are intended to be easy to override; inventory group and host variables express environment or host differences; play/task variables are narrower in scope; extra variables supplied with `-e` have very high precedence. Ansible has more precedence layers than this summary, so consult the version-matched precedence guide when two definitions conflict.

Use `ansible-inventory --host <name>` to inspect the effective inventory data for a host, and a temporary, non-sensitive debug task to confirm the value resolved in the play context. Avoid printing secrets. Keep one authoritative definition where practical instead of duplicating a variable across inventory, role vars, play vars, and command-line overrides.

## Q207. What is the difference between `import_tasks` and `include_tasks`?

**Answer**

`import_tasks` is static: Ansible expands the imported tasks while parsing the playbook. It is useful when the task file is known in advance and you want static expansion and validation.

`include_tasks` is dynamic: Ansible loads the task file at runtime. It is useful when the file depends on a runtime variable, a condition, or a loop. Conditions on dynamic includes control whether the include is loaded; conditions on statically imported tasks are evaluated for the imported tasks. Be explicit about this distinction when applying tags, variables, loops, and conditions so operators can predict which tasks will execute.

```yaml
tasks:
  - name: Load the selected operating-system tasks at runtime
    ansible.builtin.include_tasks: "{{ ansible_facts.os_family | lower }}.yml"
```

Use roles for cohesive reusable components with their own tasks, handlers, defaults, templates, and files. Use includes/imports to organize task files within a play or role; use collections to distribute reusable content across projects.

## Q208. What does a registered result look like when a task uses a loop?

**Answer**

`register` on a looped task stores an aggregate result. Individual item results are available under `.results`; each entry includes the item and that item's module result. Do not treat the aggregate as if it were the result for only the last item.

```yaml
tasks:
  - name: Check each required endpoint
    ansible.builtin.uri:
      url: "{{ item }}"
      status_code: 200
      return_content: false
    loop: "{{ health_urls }}"
    register: endpoint_checks
    changed_when: false

  - name: Report failed endpoints
    ansible.builtin.debug:
      msg: "{{ item.item }} returned status {{ item.status | default('unavailable') }}"
    loop: "{{ endpoint_checks.results }}"
    when: item.failed | default(false)
```

Keep the loop's result shape and host scope in mind when using it in a later task. For large fleets, bound concurrency and avoid registering or printing sensitive response bodies.

## Q209. How do `block`, `rescue`, and `always` handle Ansible task failures?

**Answer**

Tasks in `block` run normally. If a task fails, `rescue` can attempt a controlled recovery and `always` runs cleanup or evidence collection afterward. Invalid task definitions and unreachable hosts do not trigger these sections. A successful rescue lets the play continue, so record the original failure and make the recovery outcome visible; do not use `ignore_errors` to hide an unsafe state.

**Reference:** [Ansible blocks and error handling](https://docs.ansible.com/ansible/latest/playbook_guide/playbooks_blocks.html).

## Q210. How should Ansible privilege escalation be configured?

**Answer**

Use `become` only for tasks that need elevated privileges, run as the narrowest appropriate account, and scope escalation at the task, role, or play that requires it. Keep SSH and escalation credentials in an approved secret mechanism, restrict who can access them, and avoid logging them. Validate the target account and permissions in a test environment before a fleet rollout.

**Reference:** [Ansible privilege escalation](https://docs.ansible.com/ansible/latest/playbook_guide/playbooks_privilege_escalation.html).

## Q211. What is the difference between Ansible check mode and a real test?

**Answer**

Check mode asks supported modules to predict changes without applying them; diff mode can show proposed file changes. Module support and prediction completeness vary, so a clean check-mode run does not prove a playbook will succeed or be safe. Combine syntax validation, linting, isolated integration tests, idempotence checks, canaries, and health assertions.

**Reference:** [Ansible check mode](https://docs.ansible.com/ansible/latest/playbook_guide/playbooks_checkmode.html).

## Q212. What are Ansible facts, and when should fact gathering or caching be used?

**Answer**

Facts are discovered data about a managed host, such as its operating system, interfaces, and memory, usually collected by the `setup` module. Gather only what the play needs when startup time or data exposure matters. Fact caching can reuse data across runs, but it introduces freshness and invalidation concerns; cached facts are not a durable application database or secret store.

**Reference:** [Ansible facts and magic variables](https://docs.ansible.com/ansible/latest/playbook_guide/playbooks_vars_facts.html).

## Q213. How do you pass extra variables to an Ansible playbook?

**Answer**

Use `--extra-vars` (or `-e`) for explicit run-time overrides. It accepts key/value strings, JSON, or a YAML/JSON file:

```sh
ansible-playbook site.yml -e "release_version=2.4.1"
ansible-playbook site.yml -e '{"release_version":"2.4.1","deploy":true}'
ansible-playbook site.yml -e @vars/release.yml
```

Extra vars have very high precedence, so validate inputs and avoid using them to conceal conflicting variable definitions. Do not pass secrets on a command line that may be captured in shell history or process metadata; use Vault or an approved secret-manager integration and suppress sensitive task output with `no_log`.

**Reference:** [Ansible variable precedence](https://docs.ansible.com/ansible/latest/playbook_guide/playbooks_variables.html#understanding-variable-precedence).

## Q214. How do Ansible loops work, and how do you keep loop output readable?

**Answer**

Use `loop` to execute a task once per list item, keeping the desired state in an idempotent module:

```yaml
- name: Ensure required packages are installed
  ansible.builtin.package:
    name: "{{ item }}"
    state: present
  loop:
    - curl
    - jq
  loop_control:
    label: "{{ item }}"
```

For dictionaries, iterate over structured items and refer to named keys rather than relying on positional values. When registering a result from a loop, inspect `result.results`; the aggregate result has one entry per item. Use a concise `loop_control.label` when full items are noisy or sensitive, and never print secret-bearing items.

**Reference:** [Ansible loops](https://docs.ansible.com/ansible/latest/playbook_guide/playbooks_loops.html).

## Q215. What does an Ansible lookup plugin do, and how is it different from a module?

**Answer**

Lookup plugins obtain data while Ansible is rendering tasks on the controller; modules run tasks against managed hosts (or a delegated host). For example:

```yaml
vars:
  deploy_environment: "{{ lookup('ansible.builtin.env', 'DEPLOY_ENV', default='dev') }}"
  template_files: "{{ query('ansible.builtin.fileglob', 'templates/*.j2') }}"

tasks:
  - name: Show selected environment
    ansible.builtin.debug:
      msg: "Deploying to {{ deploy_environment }}"

  - name: Inspect matching templates
    ansible.builtin.debug:
      msg: "{{ item }}"
    loop: "{{ template_files }}"
```

`query()` returns a list and is convenient for loop input; lookup behavior and return types depend on the plugin. A controller-side environment or file lookup does not read the target host's environment or filesystem. Protect values that may contain credentials and use a purpose-built secret-manager lookup where appropriate.

**Reference:** [Ansible lookups](https://docs.ansible.com/ansible/latest/playbook_guide/playbooks_lookups.html).

## Task data-flow and handler timing

```mermaid
flowchart LR
    SOURCE[Inventory, role defaults, vars files] --> TASK[Task executes on a host]
    TASK --> REG[register captures result]
    REG --> NEXT[Later task reads result on that host]
    NEXT --> FACT[set_fact derives host-scoped value]
    FACT --> HOSTVARS[Deliberate hostvars read]
    UPDATE[Changed configuration task] -->|notify| QUEUE[Handler queued once]
    QUEUE --> END[End of play or flush_handlers]
    END --> VERIFY[Health check and rollout decision]
    FAIL[Task failure] -. may suppress pending handler .-> QUEUE
```

For another playbook process or CI job, pass a validated artifact explicitly; `register` and ordinary host variables are not cross-job storage.

## Official references

- [Collections](https://docs.ansible.com/ansible/latest/collections_guide/collections_index.html)
- [Variables](https://docs.ansible.com/ansible/latest/playbook_guide/playbooks_variables.html)
- [Handlers](https://docs.ansible.com/ansible/latest/playbook_guide/playbooks_handlers.html)
- [Reusing tasks and roles](https://docs.ansible.com/ansible/latest/playbook_guide/playbooks_reuse.html)
- [Loops](https://docs.ansible.com/ansible/latest/playbook_guide/playbooks_loops.html)
