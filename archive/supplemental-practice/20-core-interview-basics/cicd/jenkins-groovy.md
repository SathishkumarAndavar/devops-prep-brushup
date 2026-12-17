# Jenkins and Groovy: core interview question

## Q311. What belongs in a Jenkins Pipeline, and how should secrets be handled?

**Answer**

Keep the pipeline definition in version control, use explicit stages and agents, and make artifact promotion and test gates visible. Bind credentials only for the step that needs them, avoid printing or interpolating secrets into logs, and restrict who can modify trusted pipeline code. Separate build from deployment permissions and retain enough metadata to reproduce and roll back a release.

**Reference:** [Jenkins Pipeline](https://www.jenkins.io/doc/book/pipeline/).

## Q357. What does the Jenkins Pipeline Groovy DSL describe?

**Answer**

A `Jenkinsfile` uses Jenkins Pipeline's DSL to define agents, stages, steps, conditions, and post-build actions. Declarative Pipeline uses a structured `pipeline { agent; stages; post }` form with validation and clear conventions; Scripted Pipeline uses Groovy control flow inside `node` and `stage` blocks for more dynamic logic. Prefer Declarative for standard delivery flows and add Scripted logic only when it materially improves the design.

**Reference:** [Jenkins Pipeline syntax](https://www.jenkins.io/doc/book/pipeline/syntax/).

### Example Jenkinsfiles

Declarative Pipeline uses a structured block:

```groovy
pipeline {
  agent any
  stages {
    stage('Test') {
      steps {
        sh './scripts/test.sh'
      }
    }
    stage('Build') {
      steps {
        sh 'docker build -t app:${BUILD_NUMBER} .'
      }
    }
  }
  post {
    always {
      echo 'Record the result and publish approved test reports'
    }
  }
}
```

Scripted Pipeline uses Groovy control flow inside a `node` block:

```groovy
node {
  try {
    stage('Test') {
      sh './scripts/test.sh'
    }
    stage('Build') {
      sh 'docker build -t app:${BUILD_NUMBER} .'
    }
  } finally {
    echo "Pipeline completed with result: ${currentBuild.currentResult}"
  }
}
```

The commands are examples; use a trusted agent, scoped credentials, and the repository's actual test/build commands. Keep secrets out of Groovy interpolation and logs.

## Q358. What are Jenkins Shared Libraries, and what should a team watch for in Pipeline Groovy?

**Answer**

Shared Libraries package reviewed pipeline steps and conventions for reuse across repositories. Version and test the library, restrict write access to trusted code, and keep application-specific decisions visible in each `Jenkinsfile`. Pipeline Groovy is CPS-transformed so Jenkins can pause and resume execution; some ordinary Groovy or Java calls can cause CPS method mismatches. Keep pipeline steps in CPS-compatible code and use `@NonCPS` only for small, pure computations that do not call Pipeline steps.

**Reference:** [Jenkins Shared Libraries](https://www.jenkins.io/doc/book/pipeline/shared-libraries/) and [Pipeline CPS method mismatches](https://www.jenkins.io/doc/book/pipeline/cps-method-mismatches/).
