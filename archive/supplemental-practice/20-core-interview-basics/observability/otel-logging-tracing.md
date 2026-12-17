# OpenTelemetry, logging, and tracing: core interview question

## Q327. How do traces, metrics, and logs work together during an incident?

**Answer**

Metrics show aggregate trends and alertable symptoms, traces follow a request across service boundaries, and logs provide detailed event context. Correlate them with trace and span identifiers and consistent resource attributes, while controlling sensitive data and high-cardinality fields. OpenTelemetry standardizes collection and transport; it does not itself guarantee useful instrumentation or a backend.

**Reference:** [OpenTelemetry observability primer](https://opentelemetry.io/docs/concepts/observability-primer/).
