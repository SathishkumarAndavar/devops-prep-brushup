# Ansible specialist guide

[← Specialist topic map](../10-specializations.md#choose-a-specialist-route)

## Ansible and private/hybrid cloud

Discuss inventory and credential boundaries, idempotence, check mode, drift, serial rollout, delegated tasks, secret handling, disconnected environments, and recovery if only part of a fleet is updated. Compare configuration management with immutable-image and Kubernetes approaches by workload and operational constraint.

```mermaid
flowchart LR
    CHANGE[Reviewed playbook change] --> CHECK[Syntax, lint, policy, and secret checks]
    CHECK --> INVENTORY[Resolve approved inventory and host groups]
    INVENTORY --> PREFLIGHT[Connectivity, become, Python, and package-source checks]
    PREFLIGHT --> CHECKMODE[Check mode / diff where supported]
    CHECKMODE --> CANARY[Apply to one host or small serial batch]
    CANARY --> VERIFY{Health and intended state verified?}
    VERIFY -->|No| STOP[Stop batch, capture diff and recover host]
    VERIFY -->|Yes| NEXT[Continue serial rollout]
    NEXT --> DRIFT[Recheck idempotence and configuration drift]
    DRIFT --> DONE[Record completion and remaining exceptions]
```

Check mode is not a universal prediction of every module's behavior. Keep credentials in a secret manager, limit privilege escalation, and define how disconnected hosts receive trusted packages and how partial rollout is resumed safely.

Reference: [Ansible/private cloud bank](../../read.html?path=archive/historical/phase-3-advanced-specializations-and-resume/21-ansible-private-hybrid-cloud/README.md).

## Ansible collections, variables, and task-to-task data flow

### Collections and roles

An Ansible **collection** is a versioned distribution unit for modules, plugins, roles, and playbooks under a namespace/name such as `community.general`. Use a fully qualified collection name (FQCN), for example `ansible.builtin.template` or `community.general.some_module`, to make ownership and lookup explicit. Pin collection versions in `collections/requirements.yml`, install them as part of a reproducible execution environment, and review collection origin, release notes, dependencies, and compatibility before upgrading. A role is a reusable organization of tasks, handlers, defaults, vars, templates, and files; roles can be packaged inside collections.

```yaml
# collections/requirements.yml
collections:
  - name: community.general
    version: "REPLACE_WITH_REVIEWED_VERSION"
```

The version string is a pinning placeholder; replace it with the reviewed version your execution environment supports.

```bash
ansible-galaxy collection install -r collections/requirements.yml
ansible-doc community.general.some_module
```

### Where variables live and how a value reaches the next task

| Need | Mechanism | Scope / caution |
|---|---|---|
| Defaults a role user may override | `roles/<role>/defaults/main.yml` | Lowest-precedence role defaults |
| Inventory-specific configuration | `group_vars/` and `host_vars/` | Follows inventory/group/host relationships and variable precedence |
| Include structured YAML at runtime | `vars_files` or `include_vars` | Keep environment-specific config separate from task logic |
| Capture a task result | `register: result` | Result is available to later tasks for that host/run; loop results are under `result.results` |
| Compute a host-scoped value | `set_fact` | Available to later tasks for that host; persists across runs only if fact caching is configured and used |
| Read another host's known value | `hostvars[host].variable` | Requires the host/value to have been populated; handle execution order and unreachable hosts |
| Pass data to another CI/job process | Explicit artifact, API output, or approved automation-controller mechanism | An Ansible `register` variable does not automatically cross process/job boundaries; scrub secrets and validate the serialized contract |
| Store credentials | Ansible Vault or an approved secret-manager lookup/plugin | Restrict controller access; use `no_log: true` on tasks that could print secret values |

```yaml
- name: Render validated application configuration
  ansible.builtin.template:
    src: app.yml.j2
    dest: /etc/example/app.yml
    owner: root
    mode: "0640"
    validate: "/usr/local/bin/example --check-config %s"
  register: app_config
  notify: Restart example service

- name: Report whether this run changed the configuration
  ansible.builtin.debug:
    msg: "Configuration changed: {{ app_config.changed }}"

handlers:
  - name: Restart example service
    ansible.builtin.service:
      name: example
      state: restarted
```

`register` is the direct answer when a later task needs a prior task's stdout, result, or `changed` status. Use `set_fact` for a derived host-specific value, not as a secret store. For a value produced on one host and consumed on another, deliberately expose it via `hostvars` or a controller/pipeline artifact and account for inventory, ordering, and failure. Do not assume task variables automatically pass between independent playbook or CI jobs.

```mermaid
flowchart LR
    SOURCES[Role defaults, inventory vars, vars_files, vault] --> CONTEXT[Resolved host/task variable context]
    TASK1[Task runs module] --> REG[register: task_result]
    REG --> NEXT[Later task: when / template / module argument]
    CONTEXT --> TASK1
    NEXT --> FACT[set_fact for a derived host-scoped value]
    FACT --> HOSTVARS[hostvars for deliberate cross-host read]
    FACT --> ARTIFACT[Explicit sanitized artifact for another job/run]
    VAULT[Vault or secret manager] -. least-privilege secret lookup .-> CONTEXT
```

Treat the variable source and its scope as part of the interface. Check precedence when a value unexpectedly changes, and never serialize credentials into a pipeline artifact just to pass them to the next job.

### Ansible collections and variable-flow questions

1. **What is an Ansible collection, and how do you make its use reproducible?**

   A collection packages namespaced modules, plugins, roles, and playbooks. Call tasks with FQCNs, pin reviewed versions in `collections/requirements.yml`, install from a controlled source in the execution environment, and test the collection against the supported `ansible-core` and target-platform versions. Avoid depending on whichever unpinned collection happens to be installed on a developer laptop.

2. **Where do you store variables for defaults, environment values, host-specific values, and secrets?**

   Put overridable role defaults in role defaults, inventory-specific values in `group_vars`/`host_vars`, and structured files in reviewed `vars_files`/`include_vars` as appropriate. Keep secrets in Ansible Vault or an approved secret manager and protect task output with `no_log` where needed. State the precedence source when two values conflict; avoid scattering duplicate definitions across many layers.

3. **A task creates a deployment artifact and the next task needs its path and result. How do you pass it?**

   Add `register: build_result` to the first task and read `build_result.stdout`, `build_result.rc`, or `.changed` in a later task on the same host/run. For a derived value, use `set_fact`; for loop tasks, inspect `.results`. If the next step is another playbook process or CI job, explicitly publish a non-secret artifact/output and validate it when consumed.

4. **How would a task on one host provide a value to a task on another host?**

   Register or set the producing host fact, then read `hostvars['producer'].value` after the value is available. Make the producing host part of the play/inventory, account for `serial`, delegation, skipped/unreachable hosts, and cache behavior, and use an external store for cross-run or cross-controller data. Do not use an accidental execution order as a data contract.

### Extra variables, loops, and lookups

Use `--extra-vars` (`-e`) for explicit run-time overrides, such as a reviewed release version:

```sh
ansible-playbook site.yml -e "release_version=2.4.1"
ansible-playbook site.yml -e '{"release_version":"2.4.1","deploy":true}'
ansible-playbook site.yml -e @vars/release.yml
```

Extra vars have very high precedence, so validate them and do not pass secrets on a command line that may be recorded in shell history or process metadata. Use a secret manager or Vault for credentials and protect output with `no_log` where appropriate.

Use `loop` to apply a task to structured items while retaining idempotent module behavior:

```yaml
- name: Ensure required packages are installed
  ansible.builtin.package:
    name: "{{ item }}"
    state: present
  loop:
    - curl
    - jq
```

Lookup plugins run on the Ansible controller, not the managed host. For example, `lookup('ansible.builtin.env', 'DEPLOY_ENV')` reads the controller's environment; `query('ansible.builtin.fileglob', 'templates/*.j2')` returns a list suitable for looping. Use `query()` when a list is expected, and do not assume a controller-side lookup reads a file or environment variable on the target machine.

## Ansible idempotency and safe repeatability

Idempotency means repeatedly applying the same automation to an already-correct system produces no further unintended change. Prefer resource modules that express final state (`present`, `started`, exact file content, package version) over imperative commands. A handler should run only when a task reports a real change.

```mermaid
flowchart LR
    PLAY[Run playbook] --> CHECK[Module reads current state]
    CHECK --> MATCH{Already in desired state?}
    MATCH -->|Yes| NOOP[changed=false, no handler]
    MATCH -->|No| APPLY[Apply minimal correction]
    APPLY --> CHANGED[changed=true, notify handler if required]
    CHANGED --> VERIFY[Verify service / config health]
    NOOP --> RERUN[Run same playbook again]
    VERIFY --> RERUN
    RERUN --> CHECK
```

Use `ansible.builtin.command`/`shell` only when a suitable module is unavailable. These modules cannot infer the desired final state from an arbitrary command. `creates`/`removes` can guard a command with a file condition; `changed_when` can correct change reporting, but does not make the underlying operation safe to repeat. Check-mode support is module-dependent and may be partial. Validate idempotency by running the playbook twice against a representative host and ensuring the second run reports no unexpected changes.

### Ansible idempotency interviewer questions

1. **What does idempotency mean in Ansible, and how do you prove a playbook is idempotent?**

   The same desired-state run should converge once; a repeat against that state should make no unintended changes. Prefer stateful modules, run twice in a safe environment, inspect the second-run `changed` counts and handlers, and test failure/retry paths. Idempotency is a property of task behavior and inputs, not a guarantee that every playbook/module has it automatically.

2. **A playbook uses `shell: useradd ...` and creates duplicate side effects on rerun. How do you fix it?**

   Replace it with the account/user module and explicit desired properties such as `state: present`; let the module inspect current state. If a command is unavoidable, add a correct state check/guard and define `changed_when`, `failed_when`, and check-mode behavior carefully. A marker file is only valid if it tracks the actual resource state and handles partial failures/version changes.

3. **How do you ensure a configuration change restarts a service once, but an unchanged second run does not?**

   Use `template` or `copy` with desired content and notify a named handler. Ansible queues the handler when the task reports changed, then runs it at the normal handler flush point; repeated notifications to that handler run it once for that play. Validate configuration before restarting when supported, then use a health check and a serial/canary rollout for fleet changes.

4. **Why does `changed_when: false` not make an arbitrary command idempotent?**

   It changes Ansible's report of whether a task changed; it does not undo repeated side effects. The command might append duplicate lines, rotate data, or recreate a resource on every run even while reporting unchanged. Inspect the actual state transition and replace it with a declarative module or a safe precondition/conditional operation.

5. **Can you trust `--check` to prove every playbook is safe?**

   No. Check mode depends on module support, and arbitrary commands or custom modules may have partial/no predictive behavior. Use `--check --diff` as one review signal, understand task-specific support, and test in staging with a second run and rollback plan. Protect secrets because diff output can reveal sensitive values.

References: [Ansible playbooks: desired state and idempotency](https://docs.ansible.com/projects/ansible/latest/playbook_guide/playbooks_intro.html), [Ansible module introduction](https://docs.ansible.com/projects/ansible/latest/module_plugin_guide/modules_intro.html), and [command module behavior](https://docs.ansible.com/projects/ansible/latest/collections/ansible/builtin/command_module.html).

### Handlers: notification, timing, and failure behavior

A task notifies a handler only when it reports `changed`. A handler is queued, runs once even if multiple tasks notify it, and runs in **handler definition order**, not notification order. Handlers normally run at the end of play sections such as `pre_tasks`, `roles`/`tasks`, and `post_tasks`. Use `meta: flush_handlers` when a queued restart must happen before a later verification step.

```yaml
tasks:
  - name: Install validated application config
    ansible.builtin.template:
      src: app.yml.j2
      dest: /etc/example/app.yml
      validate: "/usr/local/bin/example --check-config %s"
    notify: application configuration changed

  - name: Apply the pending restart before health validation
    ansible.builtin.meta: flush_handlers

  - name: Check the application endpoint
    ansible.builtin.uri:
      url: http://127.0.0.1:8080/health
      status_code: 200

handlers:
  - name: Restart example
    ansible.builtin.service:
      name: example
      state: restarted
    listen: application configuration changed
```

`listen` lets several handlers subscribe to one notification topic. By default, a later task failure can prevent queued handlers from running on that host; `force_handlers` can change this for ordinary task failures, but cannot run a handler on an unreachable host. Decide deliberately whether a restart is safe after a failed deployment, and keep recovery and health checks explicit.

References: [Ansible handlers](https://docs.ansible.com/ansible/latest/playbook_guide/playbooks_handlers.html), [handler topics and `listen`](https://docs.ansible.com/ansible/latest/playbook_guide/playbooks_handlers.html#naming-handlers), and [Ansible blocks](https://docs.ansible.com/ansible/latest/playbook_guide/playbooks_blocks.html).
