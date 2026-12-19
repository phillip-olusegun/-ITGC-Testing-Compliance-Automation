# Phase 3 – Technical Environment Setup

## Objective

Prepare the AWS-hosted Ubuntu environment for technical ITGC testing, security configuration assessments and automated evidence collection.

## Technology Stack

| Tool | Version | Purpose |
|---|---|---|
| Bash | 5.3.9 | Linux administration, control testing and evidence automation |
| Git | 2.53.0 | Version control |
| Python | 3.14.4 | Automated control testing and compliance assessment |
| Pip | 25.1.1 | Python package management |
| Lynis | 3.1.6 | Linux security configuration assessment |

## Implementation

- Configured Git identity using a GitHub noreply email address.
- Established secure connectivity to GitHub using a repository-specific ED25519 deploy key.
- Cloned the project repository and validated read/write access.
- Created an isolated Python virtual environment.
- Configured and tested `.gitignore` exclusion rules.
- Installed Lynis and reviewed its configuration and scheduled assessment timer.
- Established dedicated directories for Bash and Python scripts, audit evidence, test results and findings.
- Transferred supporting evidence from Windows to Ubuntu using SCP.

## Challenges and Resolutions

| Challenge | Resolution |
|---|---|
| GitHub repository authentication | Configured a dedicated SSH deploy key and verified GitHub's host fingerprint. |
| Python virtual environment creation failed | Identified the missing dependency, installed `python3.14-venv` and successfully recreated the environment. |
| Potential accidental inclusion of credentials and generated files | Implemented and validated `.gitignore` exclusion rules. |

## Validation and Supporting Evidence

Software availability, Python environment isolation, GitHub connectivity, repository synchronisation and file exclusion rules were successfully validated.

- [Software Readiness Validation](../evidence/screenshots/phase-3/11-software-readiness-validation.png)
- [Repository Validation](../evidence/screenshots/phase-3/12-repository-validation.png)

## Lessons Learned

This phase enable me to build hands-on experience with Linux package management, SSH authentication, Git workflows, dependency isolation and secure evidence transfer.

I also learned that successful technical execution does not necessarily indicate control effectiveness. For example, Lynis can complete an assessment successfully while identifying security weaknesses.

In a production environment, repository access would be subject to stronger credential lifecycle management, independent change approval, branch protection and automated secret scanning.

## Outcome

The technical environment is ready for Linux security assessments and automated ITGC testing using Bash and Python.

**Status: Completed**
