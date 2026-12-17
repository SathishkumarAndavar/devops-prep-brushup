# Shell and Bash: core interview question

## Q306. How do you make a Bash script safer to run in automation?

**Answer**

Quote expansions, validate arguments and required tools, use explicit paths and predictable working directories, and make destructive actions opt-in. `set -euo pipefail` can expose many errors but has context-dependent behavior, so handle expected non-zero statuses explicitly and do not treat it as a substitute for checks. Use traps for cleanup, log decisions, and test with representative inputs and ShellCheck.

**Reference:** [GNU Bash manual](https://www.gnu.org/software/bash/manual/bash.html) and [ShellCheck](https://www.shellcheck.net/).

## Q377. How would you write a small, reliable HTTP health-check script?

**Answer**

Validate the input, quote expansions, set a connection/overall timeout, and propagate a non-zero status when the endpoint fails. For example:

```bash
#!/usr/bin/env bash
set -euo pipefail

url="${1:?Usage: health-check.sh URL}"
curl --fail --silent --show-error --connect-timeout 2 --max-time 5 "$url" >/dev/null
printf 'Health check passed: %s\n' "$url"
```

Run it against a known endpoint and treat DNS, TLS, HTTP status, and timeout failures as distinct signals where troubleshooting requires it. A health check should be bounded and should not perform destructive actions.

**Reference:** [GNU Bash manual](https://www.gnu.org/software/bash/manual/bash.html) and [curl manual](https://curl.se/docs/manpage.html).

## Q378. How do you ensure a shell script cleans up temporary files after success or failure?

**Answer**

Create a unique temporary directory, retain its exact path, and register cleanup with `trap` so normal exit and common termination signals remove only the directory created by this run.

```bash
#!/usr/bin/env bash
set -euo pipefail

tmpdir="$(mktemp -d "${TMPDIR:-/tmp}/devops-check.XXXXXX")"
cleanup() {
  rm -rf -- "$tmpdir"
}
trap cleanup EXIT

printf 'Temporary workspace: %s\n' "$tmpdir"
# Put bounded, non-destructive intermediate work here.
```

Do not construct cleanup paths from unchecked user input or use a broad wildcard. Add `ERR` handling only when the script needs explicit error reporting; `set -e` has context-dependent behavior and does not replace validation.

**Reference:** [GNU Bash manual: signal and exit traps](https://www.gnu.org/software/bash/manual/bash.html#Signals).
