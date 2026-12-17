# Cloud object storage: core interview question

## Q338. When do you choose object, block, or file storage?

**Answer**

Object storage is suited to durable, API-accessed blobs with metadata and lifecycle policies; block storage presents volumes to a host for filesystems or databases; file storage provides a shared hierarchical namespace and file protocol. Choose by access pattern, consistency, latency, throughput, attachment, sharing, and recovery needs. Validate lifecycle deletion, versioning, encryption, and restore behavior before production.

**Reference:** [Google Cloud Storage overview](https://cloud.google.com/storage/docs/introduction).
