# Phase 2 – Lab Environment Setup

## 1. Objective

Provision and securely configure a cloud-based Linux environment to support IT General Controls (ITGC) testing, technical evidence collection and compliance automation.

## 2. Cloud Infrastructure

An AWS EC2 instance was provisioned as a dedicated testing environment for the project.

| Configuration | Details |
|---|---|
| Cloud provider | Amazon Web Services (AWS) |
| Region | US East (N. Virginia) |
| Instance name | ITGC-Lab-01 |
| Instance type | t3.micro |
| Operating system | Ubuntu 26.04.1 LTS |
| Virtual CPUs | 2 |
| Memory | 1 GiB |
| Provisioned storage | 20 GiB |
| Authentication | SSH key-based authentication |
| Development environment | VS Code Remote SSH |
| Command-line shell | Bash |

A monthly AWS budget of $5 was configured to support cost monitoring. The instance will be stopped when not in use to minimise unnecessary compute costs.

## 3. Security Configuration

The following security measures were implemented:

- Dedicated AWS security group restricting inbound SSH access to a single authorised public IPv4 address.
- RSA SSH key pair for remote authentication.
- Restricted Windows file permissions on the SSH private key.
- Independent verification of the SSH host fingerprint against the EC2 system log.
- Instance Metadata Service Version 2 (IMDSv2) enforcement.
- Remote administration through the non-root Ubuntu account using sudo where required.

## 4. Environment Validation

The following validation activities were performed successfully:

| Validation activity | Method | Result |
|---|---|---|
| EC2 instance health | AWS status checks | PASS |
| Network connectivity | Test-NetConnection on TCP port 22 | PASS |
| Server identity verification | SSH host fingerprint comparison | PASS |
| Remote authentication | SSH private key authentication | PASS |
| Operating system identification | cat /etc/os-release | PASS |
| User identification | whoami | PASS |
| Remote development connection | VS Code Remote SSH | PASS |
| Bash shell verification | echo $SHELL and ps | PASS |
| Administrative privilege identification | sudo -l | Verified |

These results establish the initial lab environment baseline and do not represent a comprehensive ITGC or security compliance assessment.

## 5. Challenges and Resolutions

| Challenge | Resolution |
|---|---|
| SSH connection timeout | Identified a source IP mismatch and updated the security group while maintaining single-IP access restrictions. |
| Private key file not found | Corrected the private key file path. |
| SSH private key rejected due to excessive file permissions | Removed unnecessary Windows group permissions and successfully authenticated. |
| Public IP and DNS changed after instance restart | Updated the local SSH configuration and revalidated network connectivity. |

## 6. Security Considerations

The Ubuntu administrator account has unrestricted, passwordless sudo privileges. This configuration is retained for the dedicated lab environment but would require further assessment against least privilege and privileged access management requirements in a production environment.

AWS infrastructure identifiers, IP addresses and authentication credentials are excluded from published project evidence where appropriate.

## 7. GRC Relevance

This phase provided practical experience in:

- Cloud infrastructure security.
- Network access control.
- Authentication and credential protection.
- Privileged access management.
- Configuration baseline validation.
- Security troubleshooting and remediation.
- Technical audit evidence collection.

## 8. Outcome

The AWS Linux lab environment was successfully provisioned, accessed and validated. Remote development through VS Code and Bash is operational, providing the foundation for automated ITGC testing and compliance evidence collection.

## 9. Supporting Evidence

Supporting screenshots of AWS provisioning, security configuration,
SSH authentication, connectivity troubleshooting and Linux environment
validation are available in the following directory:

[Phase 2 – Infrastructure and Environment Evidence](../evidence/screenshots/phase-2/)

**Status: Completed**
