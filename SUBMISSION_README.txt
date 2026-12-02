# CYBERSECURITY ASSESSMENT — SUBMISSION README

## Main Report
`07_Report/Cybersecurity_Assessment_Report.pdf`

## Supporting Materials

| Folder | Contents |
|---|---|
| `01_Setup/` | Lab architecture and configuration |
| `02_Reconnaissance/` | Nmap scans and service enumeration |
| `03_Vulnerability_Scans/` | Vulnerability evidence and findings register |
| `04_PCAP/` | Network packet capture, analysis and hashes |
| `05_PoC/` | Proof-of-concept documentation |
| `06_Screenshots/` | Virtual machine, network, vulnerability and Burp evidence |
| `08_Remediation/` | Remediation documentation |

## Validated Findings

### Metasploitable 2
1. Anonymous FTP authentication on TCP port 21.
2. vsFTPd 2.3.4 backdoor — CVE-2011-2523, validated with root identity output.
3. DistCC daemon command execution — CVE-2004-2687, validated with daemon-level execution.

### DVWA Web Application Testing
4. SQL Injection — an always-true input condition returned multiple user records.
5. Reflected Cross-Site Scripting (XSS) — injected JavaScript was reflected and executed in the browser.

**Note:** SQL Injection and XSS were demonstrated against DVWA at Low security. They are separate web application testing results and are not additional vulnerabilities attributed to the Metasploitable 2 host.

## Network Analysis
A 40-frame packet capture was collected and analyzed. Supporting artifacts include:

- `04_PCAP/metasploitable_assessment_updated.pcap`
- `04_PCAP/pcap_analysis.txt`
- `04_PCAP/sha256.txt`

## Remediation Status

- vsFTPd service disabled through xinetd.
- TCP port 21 subsequently verified closed; FTP connection attempts were refused.
- The backdoored vsFTPd binary was not replaced.
- DistCC remediation remains pending and was not verified.

## Assessment Limitations

- A complete Greenbone/OpenVAS scan was not completed.
- Full system-integrity verification was not performed.
- Anonymous FTP upload and download permissions were not tested.
- DVWA testing was performed at Low security and should not be interpreted as a production security assessment.

## Submission Deliverables

1. GitHub repository containing project source code and supporting artifacts.
2. Cybersecurity assessment report in PDF format.
3. Supporting evidence ZIP: `Cybersecurity_Assessment_Evidence.zip`.
4. Project demonstration video (to be recorded and added before submission).

Only activities supported by recorded evidence are represented as completed.
