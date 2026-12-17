# Ansible: core interview question

## Q315. How do you test an Ansible change before applying it to production?

**Answer**

Run syntax validation and linting, test against representative inventory in an isolated environment, and use check mode and diff where the modules support them. Verify idempotence by applying twice and checking that the second run reports no unintended changes. Check mode is only a prediction and some modules do not fully support it, so use a canary, health assertions, bounded `serial`, and an explicit recovery plan.

**Reference:** [Ansible playbook validation](https://docs.ansible.com/ansible/latest/playbook_guide/playbooks_checkmode.html).
