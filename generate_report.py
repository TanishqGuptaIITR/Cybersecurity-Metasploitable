from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.units import cm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, PageBreak,
    Image, Table, TableStyle, Preformatted
)
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics
from reportlab.lib.utils import ImageReader
import os

BASE = os.path.expanduser("~/Cybersecurity_Assignment")
OUT = os.path.join(BASE, "07_Report", "Cybersecurity_Assessment_Report.pdf")

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(
    name="CoverTitle", parent=styles["Title"],
    fontSize=25, leading=32, alignment=TA_CENTER, spaceAfter=20
))
styles.add(ParagraphStyle(
    name="SubTitle", parent=styles["Normal"],
    fontSize=13, leading=20, alignment=TA_CENTER
))
styles.add(ParagraphStyle(
    name="Section", parent=styles["Heading1"],
    fontSize=17, leading=22, textColor=colors.HexColor("#17365D"),
    spaceAfter=14
))
styles.add(ParagraphStyle(
    name="SubSection", parent=styles["Heading2"],
    fontSize=12, leading=16, textColor=colors.HexColor("#24527A"),
    spaceBefore=8, spaceAfter=6
))
styles.add(ParagraphStyle(
    name="Body2", parent=styles["BodyText"],
    fontSize=9.5, leading=14, spaceAfter=8
))
styles.add(ParagraphStyle(
    name="Small", parent=styles["BodyText"],
    fontSize=8, leading=11
))
styles.add(ParagraphStyle(
    name="CenterSmall", parent=styles["BodyText"],
    fontSize=9, leading=13, alignment=TA_CENTER
))

story = []

def P(text, style="Body2"):
    story.append(Paragraph(text, styles[style]))

def H(text):
    P(text, "Section")

def SH(text):
    P(text, "SubSection")

def para_list(items):
    for item in items:
        P("&#8226; " + item)

def page():
    story.append(PageBreak())

def add_image(path, width=15*cm, height=9*cm):
    if os.path.exists(path):
        im = Image(path)
        im._restrictSize(width, height)
        story.append(im)
        story.append(Spacer(1, 8))
    else:
        P("Image not available: " + os.path.basename(path))

def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.grey)
    canvas.drawString(2*cm, 1.1*cm, "Cybersecurity Assessment | Metasploitable 2 Lab")
    canvas.drawRightString(A4[0]-2*cm, 1.1*cm, f"Page {doc.page}")
    canvas.restoreState()

# PAGE 1: COVER
story.append(Spacer(1, 4*cm))
P("CYBERSECURITY<br/>ASSESSMENT REPORT", "CoverTitle")
P("Network Reconnaissance and Vulnerability Assessment<br/>of an Intentionally Vulnerable Linux Target", "SubTitle")
story.append(Spacer(1, 2*cm))
P("<b>Target:</b> Metasploitable 2", "CenterSmall")
P("<b>Testing platform:</b> Kali Linux on Oracle VirtualBox", "CenterSmall")
P("<b>Assessment type:</b> Controlled laboratory security assessment", "CenterSmall")
P("<b>Assessment date:</b> 30 November 2026", "CenterSmall")
story.append(Spacer(1, 4*cm))
P("Prepared for academic submission", "CenterSmall")
P("All testing described in this report was performed in an isolated, intentionally vulnerable laboratory environment.", "CenterSmall")
page()

# PAGE 2: ABSTRACT
H("2. Abstract")
P("This report documents a controlled cybersecurity assessment of a Metasploitable 2 virtual machine. The assessment was conducted from a Kali Linux virtual machine using a VirtualBox laboratory network. The work focused on identifying exposed network services, enumerating service versions, validating selected security weaknesses, documenting proof-of-concept evidence, and recommending defensive remediation.")
P("Network reconnaissance was performed using Nmap. A full TCP port scan identified 30 open TCP ports on the target at the time of testing. Three findings were independently validated: anonymous FTP authentication on TCP port 21, the backdoor associated with the distributed vsFTPd 2.3.4 package (CVE-2011-2523), and DistCC daemon command execution (CVE-2004-2687).")
P("The anonymous FTP test confirmed that the server accepted an anonymous login. The directory listing observed during the test was empty; file upload and download permissions were not tested. The vsFTPd backdoor test used the Nmap NSE validation script, which demonstrated execution of the id command with root identity output.")
P("A packet capture containing 40 frames was collected and analyzed. A service-level mitigation was applied to vsFTPd by disabling its xinetd service and was verified from Kali: TCP port 21 became closed and FTP connections were refused. The backdoored binary was not replaced, and DistCC remediation remains pending. A complete Greenbone scan was not completed. Burp Suite testing was performed against DVWA at Low security and demonstrated SQL injection and reflected XSS.")
SH("Keywords")
P("Network reconnaissance, vulnerability assessment, Nmap, Kali Linux, Metasploitable 2, anonymous FTP, vsFTPd, DistCC, CVE-2011-2523, CVE-2004-2687, packet analysis, remediation.")
page()

# PAGE 3: OBJECTIVES AND SCOPE
H("3. Objectives and Scope")
SH("3.1 Objectives")
para_list([
    "Establish an isolated virtual laboratory for controlled security testing.",
    "Identify active TCP services exposed by the target machine.",
    "Enumerate service names and version information where available.",
    "Validate selected findings using controlled, documented tests.",
    "Record evidence in screenshots, scan outputs, and proof-of-concept documents.",
    "Recommend practical remediation measures for confirmed findings."
])
SH("3.2 Scope")
P("The assessment target was the Metasploitable 2 virtual machine at 192.168.56.102 during the recorded tests. The testing machine was Kali Linux. The Host-only network used the 192.168.56.0/24 subnet. The target was intentionally vulnerable and was assessed only within the controlled VirtualBox environment.")
SH("3.3 Authorization and safety")
P("The work was limited to the laboratory target created for educational security assessment. No third-party systems were included in the stated scope. The target was kept on a Host-only network rather than exposed directly to the public internet.")
SH("3.4 Assessment limitations")
P("The results represent the target's observed state during the assessment. Network services, IP addresses, and configurations may change. Findings are limited to the tests actually performed and recorded.")
page()

# PAGE 4: LAB ARCHITECTURE
H("4. Laboratory Architecture")
P("The laboratory used Oracle VirtualBox to host two virtual machines. Kali Linux acted as the assessment workstation. Metasploitable 2 acted as the intentionally vulnerable target.")
add_image(os.path.join(BASE, "01_Setup", "lab_architecture.png"), 15*cm, 11*cm)
SH("4.1 Recorded network configuration")
data = [
    ["System / Interface", "Network", "Recorded address"],
    ["Kali Linux eth0", "NAT", "10.0.2.15"],
    ["Kali Linux eth1", "Host-only", "192.168.56.103"],
    ["Metasploitable 2", "Host-only", "192.168.56.102"],
]
t = Table(data, colWidths=[5*cm, 4*cm, 5*cm])
t.setStyle(TableStyle([
    ("BACKGROUND",(0,0),(-1,0),colors.HexColor("#17365D")),
    ("TEXTCOLOR",(0,0),(-1,0),colors.white),
    ("GRID",(0,0),(-1,-1),0.5,colors.grey),
    ("FONTSIZE",(0,0),(-1,-1),9),
    ("PADDING",(0,0),(-1,-1),7),
]))
story.append(t)
story.append(Spacer(1, 10))
P("The Host-only interface provided communication between the assessment workstation and the target. Kali's NAT interface provided a separate route for updates and internet access. The target was configured with Host-only networking only.")
page()

# PAGE 5: METHODOLOGY
H("5. Assessment Methodology")
SH("5.1 Preparation")
P("The virtual machines were configured in VirtualBox. The target and testing workstation were placed on the Host-only network. Connectivity was checked before conducting reconnaissance.")
SH("5.2 Discovery and reconnaissance")
P("Nmap was used to identify open TCP ports. Initial scans were followed by a full TCP port scan and targeted service enumeration. Scan outputs were retained in normal, grepable, and XML formats where generated.")
SH("5.3 Service enumeration")
P("Selected services were examined using Nmap service detection and default scripts. This provided additional information about service versions and exposed functionality.")
SH("5.4 Validation")
P("Selected findings were checked using specific validation procedures. Anonymous FTP access was confirmed through an FTP login attempt. The vsFTPd backdoor was checked using the Nmap ftp-vsftpd-backdoor NSE script.")
SH("5.5 Documentation")
P("The assessment records include analysis notes, finding descriptions, proof-of-concept documents, screenshots, and an evidence log. Evidence is associated with the finding it supports.")
page()

# PAGE 6: TOOLS
H("6. Tools and Technologies")
data = [
    ["Tool / Technology", "Purpose"],
    ["Kali Linux", "Security assessment workstation"],
    ["Oracle VirtualBox", "Virtual machine hosting and network isolation"],
    ["Metasploitable 2", "Intentionally vulnerable assessment target"],
    ["Nmap", "Port scanning, service detection and NSE validation"],
    ["Nmap NSE", "Targeted FTP and vsFTPd validation scripts"],
    ["Greenbone / OpenVAS", "Vulnerability management and scanner platform; services were started, but a completed scan is not claimed here"],
    ["FTP client", "Manual verification of anonymous FTP authentication"],
    ["ReportLab", "Generation of this PDF report"],
]
t = Table(data, colWidths=[5*cm, 9*cm])
t.setStyle(TableStyle([
    ("BACKGROUND",(0,0),(-1,0),colors.HexColor("#17365D")),
    ("TEXTCOLOR",(0,0),(-1,0),colors.white),
    ("GRID",(0,0),(-1,-1),0.5,colors.grey),
    ("FONTSIZE",(0,0),(-1,-1),8.5),
    ("VALIGN",(0,0),(-1,-1),"TOP"),
    ("PADDING",(0,0),(-1,-1),6),
]))
story.append(t)
story.append(Spacer(1, 10))
P("Tool output was treated as evidence only to the extent supported by the recorded command results. A detected version alone was not treated as proof of exploitability.")
page()

# PAGE 7: RECONNAISSANCE
H("7. Network Reconnaissance")
P("The target was scanned at 192.168.56.102. The full TCP scan identified 30 open TCP ports. The service inventory below is transcribed from the recorded Nmap full version scan.")
ports = [
("21","FTP","vsftpd 2.3.4"),("22","SSH","OpenSSH 4.7p1"),
("23","Telnet","Linux telnetd"),("25","SMTP","Postfix smtpd"),
("53","DNS","ISC BIND 9.4.2"),("80","HTTP","Apache 2.2.8"),
("111","RPC","rpcbind"),("139/445","SMB","Samba 3.X–4.X"),
("512/513/514","Remote services","rexec / rlogin / rsh"),
("1099/36861","Java RMI","GNU Classpath registry"),
("1524","Bindshell","Metasploitable root shell"),
("2049","NFS","NFS v2–v4"),("2121","FTP","ProFTPD 1.3.1"),
("3306","Database","MySQL 5.0.51a"),("3632","distccd","distccd v1"),
("5432","Database","PostgreSQL 8.3.x"),("5900","VNC","Protocol 3.3"),
("6000","X11","Access denied"),("6667/6697","IRC","UnrealIRCd"),
("8009","AJP","AJP13?"),("8180","HTTP","Apache Tomcat"),
("8787","DRb","Ruby DRb RMI"),("47969","RPC","mountd"),
("56281","RPC","status"),("57410","RPC","nlockmgr")
]
rows = [["Port(s)", "Service", "Observed version / detail"]] + [list(x) for x in ports]
t = Table(rows, colWidths=[3*cm, 3.3*cm, 7.7*cm], repeatRows=1)
t.setStyle(TableStyle([
    ("BACKGROUND",(0,0),(-1,0),colors.HexColor("#17365D")),
    ("TEXTCOLOR",(0,0),(-1,0),colors.white),
    ("GRID",(0,0),(-1,-1),0.35,colors.grey),
    ("FONTSIZE",(0,0),(-1,-1),7.2),
    ("VALIGN",(0,0),(-1,-1),"TOP"),
    ("PADDING",(0,0),(-1,-1),4),
]))
story.append(t)
page()

# PAGE 8: ENUMERATION
H("8. Targeted Service Enumeration")
P("Targeted service enumeration focused on FTP, distccd, IRC, and Ruby DRb services. The recorded command was:")
story.append(Preformatted(
"nmap --privileged -n -sC -sV -p 21,3632,6667,6697,8787 "
"-oA metasploitable_service_enum 192.168.56.102",
    styles["Code"]
))
SH("8.1 Observations")
para_list([
    "TCP port 21: vsFTPd 2.3.4 was identified.",
    "The ftp-anon script reported that anonymous FTP login was allowed.",
    "TCP port 3632: distccd v1 was identified.",
    "TCP ports 6667 and 6697: UnrealIRCd was identified.",
    "TCP port 8787: Ruby DRb RMI was identified."
])
SH("8.2 Interpretation")
P("Service enumeration narrows the scope for further investigation. The presence of an older service version can indicate a need for review, but version information alone does not establish that a particular exploit works against the installed build. Findings in this report are labelled confirmed only when a validation result is available.")
SH("8.3 Scan artifacts")
P("The reconnaissance folder contains Nmap output in .nmap, .gnmap, and .xml formats for initial, full-version, and targeted service-enumeration scans.")
page()

# PAGE 9: FINDING 1
H("9. Finding 1 — Anonymous FTP Authentication")
SH("9.1 Summary")
P("<b>Asset:</b> Metasploitable 2<br/><b>Service:</b> FTP / vsFTPd<br/><b>Port:</b> TCP 21<br/><b>Severity:</b> Configuration weakness; severity depends on accessible data and permissions<br/><b>Status:</b> Confirmed")
SH("9.2 Evidence and validation")
P("The Nmap ftp-anon script reported: “Anonymous FTP login allowed (FTP code 230)”. A manual FTP session also returned “230 Login successful” after the anonymous username was supplied.")
SH("9.3 Observed impact")
P("Anonymous authentication allows users without an individual account to access the FTP service. During the manual inspection, the root directory listing was empty. No files were observed in that listing. Upload and download permissions were not tested, so this assessment does not claim that arbitrary files could be read or uploaded.")
SH("9.4 Recommendation")
para_list([
    "Disable anonymous FTP authentication unless there is a documented business need.",
    "If anonymous access is required, confine it to a dedicated directory.",
    "Apply read-only permissions unless write access is explicitly required.",
    "Monitor authentication and file-access logs.",
    "Prefer SFTP or another appropriately secured file-transfer mechanism."
])
SH("9.5 Evidence reference")
P("E005_anonymous_ftp_validation.png; ftp_anonymous_access.txt; POC-02_anonymous_ftp.txt.")
page()

# PAGE 10: FINDING 2
H("10. Finding 2 — vsFTPd Backdoor")
SH("10.1 Summary")
P("<b>Asset:</b> Metasploitable 2<br/><b>Service:</b> vsFTPd 2.3.4<br/><b>Port:</b> TCP 21<br/><b>CVE:</b> CVE-2011-2523<br/><b>CVSS v3.1:</b> 9.8 Critical<br/><b>Status:</b> Confirmed by targeted validation")
SH("10.2 Technical description")
P("The affected vsFTPd 2.3.4 distribution released in the June 30–July 3, 2011 period contained a malicious backdoor. The issue is associated with CVE-2011-2523. The CVE should not be generalized to every legitimate vsFTPd 2.3.4 build; the relevant backdoored distribution is the vulnerable artifact.")
SH("10.3 Validation result")
P("The Nmap ftp-vsftpd-backdoor NSE script reported the service as vulnerable and returned the result of the id command as uid=0(root) gid=0(root). This demonstrates root-level command execution through the tested backdoor.")
SH("10.4 Risk")
P("Unauthenticated remote command execution with root privileges can compromise confidentiality, integrity, and availability of the target system. The CVSS 3.1 base score of 9.8 Critical corresponds to the vector AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H.")
SH("10.5 Recommendation")
P("Stop and disable the affected service, remove the compromised binary, install a trusted package from an official source, investigate potential compromise, and restrict unnecessary FTP exposure. Consider rebuilding the system if compromise is suspected.")
P("Evidence reference: E006_vsftpd_backdoor_validation.png; vsftpd_backdoor_CVE-2011-2523.txt; POC-01_vsftpd_backdoor.txt.")
page()

# PAGE 11: FINDING 3
H("11. Finding 3 — DistCC Daemon Command Execution")
SH("11.1 Summary")
P("<b>Asset:</b> Metasploitable 2<br/><b>Service:</b> distccd v1<br/><b>Port:</b> TCP 3632<br/><b>CVE:</b> CVE-2004-2687<br/><b>CVSS v2:</b> 9.3 High<br/><b>Status:</b> Confirmed by targeted Nmap NSE validation")
SH("11.2 Technical description")
P("The DistCC service allows distributed compilation tasks. An exposed and vulnerable DistCC daemon can permit remote command execution. The finding is associated with CVE-2004-2687.")
SH("11.3 Validation result")
P("The Nmap distcc-cve2004-2687 NSE script reported the service as vulnerable. The recorded command result identified the execution context as uid=1(daemon) gid=1(daemon). This confirms command execution with the daemon account; it does not demonstrate root privileges.")
SH("11.4 Risk")
P("Remote command execution by an unauthenticated remote party can affect confidentiality, integrity, and availability. The recorded CVSS v2 score is 9.3 High, with vector AV:N/AC:M/Au:N/C:C/I:C/A:C.")
SH("11.5 Recommendation and status")
P("Disable distccd if it is not required. If distributed compilation is required, restrict access to trusted systems, apply appropriate network filtering, and use a maintained, securely configured version. Remediation of DistCC was not performed or verified during this assessment.")
SH("11.6 Evidence")
P("E007_distcc_validation.png; the recorded Nmap NSE output; findings_register.txt.")
add_image(os.path.join(BASE, "06_Screenshots", "E007_distcc_validation.png"), 16*cm, 8*cm)
page()

# PAGE 12: POC 1
H("12. Proof of Concept — vsFTPd Backdoor")
P("The following screenshot records the Nmap NSE validation result. The script output identifies CVE-2011-2523 and displays the result of the id command.")
add_image(os.path.join(BASE, "06_Screenshots", "E006_vsftpd_backdoor_validation.png"), 16*cm, 17*cm)
P("Interpretation: the displayed uid=0(root) result confirms that the test command executed with root identity on the intentionally vulnerable target. This report does not claim an interactive shell beyond the recorded command result.")
page()

# PAGE 13: POC 2
H("13. Proof of Concept — Anonymous FTP")
P("The following screenshot records the anonymous FTP validation. The service accepted the anonymous login. The directory listing observed during manual inspection was empty.")
add_image(os.path.join(BASE, "06_Screenshots", "E005_anonymous_ftp_validation.png"), 16*cm, 17*cm)
P("Interpretation: the evidence confirms anonymous authentication, not unrestricted file access. Upload and download tests were not performed.")
page()

# PAGE 14: REMEDIATION
H("14. Remediation and Verification")
SH("14.1 Anonymous FTP and vsFTPd service")
P("The initial anonymous FTP test returned FTP response code 230 and accepted an anonymous login. Changing anonymous_enable to NO in vsftpd.conf did not, by itself, prevent the tested anonymous login. The stronger service-level mitigation was therefore applied through the xinetd configuration.")
para_list([
    "A backup of /etc/xinetd.d/vsftpd was created.",
    "The vsFTPd xinetd service was disabled by setting disable = yes.",
    "The xinetd service was restarted.",
    "From Kali, Nmap reported TCP port 21 as closed.",
    "A subsequent FTP connection attempt was refused."
])
P("These results verify that the tested vsFTPd service on TCP port 21 was made unavailable. This disables the service rather than merely disabling anonymous authentication.")
SH("14.2 Backdoor remediation limitations")
P("The same service-level mitigation makes the tested vsFTPd backdoor inaccessible through TCP port 21. However, the compromised or backdoored binary was not removed or replaced, and a full system-integrity investigation was not performed. The host must not be considered fully remediated on this basis alone.")
SH("14.3 DistCC remediation")
P("DistCC on TCP port 3632 was confirmed vulnerable during testing. It was not disabled, patched, or subjected to post-remediation verification during this assessment.")
SH("14.4 Further defensive actions")
para_list([
    "Replace compromised software with a trusted, verified package.",
    "Investigate logs and system integrity for evidence of prior compromise.",
    "Restrict or disable unnecessary services, including DistCC.",
    "Apply firewall rules, least privilege, and supported security updates.",
    "Repeat validation after remediation and retain the resulting evidence."
])
P("Supporting records: 08_Remediation/remediation_verification.txt and 08_Remediation/remediation_guide.txt.")
page()

# PAGE 15: LIMITATIONS AND EVIDENCE
H("15. Limitations and Evidence Management")
SH("15.1 Assessment limitations")
para_list([
    "Three findings were validated: anonymous FTP authentication, the vsFTPd backdoor, and DistCC command execution.",
    "Anonymous FTP upload and download permissions were not tested; the observed directory listing was empty.",
    "The updated packet capture contains FTP protocol traffic, but it is not by itself proof of successful anonymous authentication. The separate E005 evidence records the accepted login.",
    "The vsFTPd service was disabled and its port closure verified, but the backdoored binary was not replaced and full system integrity was not established.",
    "DistCC remediation and post-remediation verification remain pending.",
    "Greenbone/OpenVAS services were started, but a completed vulnerability scan result is not included.",
    "Burp Suite web application testing was not completed."
])
SH("15.2 Packet capture")
P("The updated capture, metasploitable_assessment_updated.pcap, contains 40 Ethernet frames and 3,661 bytes over approximately 49.73 seconds. The recorded protocol hierarchy reports 34 IPv4 packets, 8 ICMP packets, 26 TCP packets, 11 FTP packets, and 6 ARP packets.")
P("SHA-256: 8f7e9ea5e69a7eea5381f832fa0c387446a5815102d7a159b04f94e82dfba035")
P("The capture documents network traffic generated during the assessment. It should be interpreted alongside the separate screenshots and command outputs.")
SH("15.3 Evidence inventory")
para_list([
    "Nmap initial, full-version, and targeted service-enumeration outputs in .nmap, .gnmap, and .xml formats.",
    "E005: anonymous FTP validation screenshot.",
    "E006: vsFTPd backdoor validation screenshot.",
    "E007: DistCC command-execution validation screenshot.",
    "Updated PCAP, pcap_analysis.txt, and sha256.txt.",
    "Three finding records and the corresponding proof-of-concept documentation.",
    "Remediation guide and post-change verification record."
])
SH("15.4 Evidence integrity")
P("Original scan outputs, screenshots, and packet captures should be retained without modification. The SHA-256 value is recorded to support integrity checking of the updated PCAP. Each evidence item should be associated with its corresponding finding and evidence-log entry.")
page()

# PAGE 16: CONCLUSION
H("16. Conclusion")
P("The assessment established an isolated VirtualBox laboratory and completed network reconnaissance of the Metasploitable 2 target. The full TCP scan identified 30 open TCP ports at the time of testing. Targeted service enumeration identified legacy services requiring further security review.")
P("Three findings were validated. Anonymous FTP authentication was accepted on TCP port 21, although the observed directory listing was empty and file-transfer permissions were not tested. The vsFTPd backdoor associated with CVE-2011-2523 was validated by Nmap NSE output showing the id command executing with root identity. DistCC command execution associated with CVE-2004-2687 was also validated, with the command running as the low-privilege daemon account.")
P("A 40-frame packet capture was collected and analyzed. The vsFTPd service was disabled through xinetd, and the mitigation was verified from Kali by observing TCP port 21 as closed and an FTP connection being refused. This was a service-level mitigation only: the backdoored binary was not replaced, and system integrity was not fully assessed.")
P("DistCC remediation remains pending. A completed Greenbone/OpenVAS scan is not included. Burp Suite testing against DVWA at Low security demonstrated SQL injection and reflected XSS. These limitations are stated to distinguish completed, evidence-supported work from outstanding tasks.")
SH("Final statement")
P("The assessment provides a reproducible record of three validated weaknesses, supporting evidence, one verified service-level mitigation, and further defensive actions required to improve the target's security posture.")
page()

# PAGE 17: APPENDIX / FILES
H("17. Appendix — Project Artifact Inventory")
P("The following project artifacts support the assessment and should be submitted alongside this report where the submission portal permits separate evidence uploads.")
SH("Setup")
P("01_Setup/lab_architecture.txt<br/>01_Setup/lab_architecture.dot<br/>01_Setup/lab_architecture.png")
SH("Reconnaissance")
P("02_Reconnaissance/metasploitable_initial_scan.*<br/>02_Reconnaissance/metasploitable_full_version_scan.*<br/>02_Reconnaissance/metasploitable_service_enum.*<br/>02_Reconnaissance/initial_scan_analysis.txt<br/>02_Reconnaissance/reconnaissance_analysis.txt<br/>02_Reconnaissance/service_enumeration_analysis.txt")
SH("Vulnerability assessment and PoCs")
P("03_Vulnerability_Scans/ftp_anonymous_access.txt<br/>03_Vulnerability_Scans/vsftpd_backdoor_CVE-2011-2523.txt<br/>03_Vulnerability_Scans/findings_register.txt<br/>05_PoC/POC-01_vsftpd_backdoor.txt<br/>05_PoC/POC-02_anonymous_ftp.txt")
SH("Screenshots and remediation")
P("06_Screenshots/E005_anonymous_ftp_validation.png<br/>06_Screenshots/E006_vsftpd_backdoor_validation.png<br/>06_Screenshots/E007_distcc_validation.png<br/>06_Screenshots/evidence_log.txt<br/>04_PCAP/metasploitable_assessment_updated.pcap<br/>04_PCAP/pcap_analysis.txt<br/>04_PCAP/sha256.txt<br/>08_Remediation/remediation_guide.txt<br/>08_Remediation/remediation_verification.txt")
SH("Reproducibility note")
P("The scan output files contain the recorded technical results. The accompanying analysis documents summarize observations. Screenshots E005, E006, and E007 provide visual evidence for the three validated findings. The updated PCAP and its analysis provide supplementary network evidence. Readers should consult the original artifacts when reproducing or independently reviewing the assessment.")
page()
# PAGE 18: WEB APPLICATION TESTING
H("18. Web Application Security Testing")

P("Additional web application testing was performed against Damn Vulnerable Web Application (DVWA) in the isolated laboratory. DVWA was configured at Low security for these demonstrations. These results apply to the DVWA training application and are separate from the three infrastructure findings on Metasploitable 2.")

SH("18.1 SQL Injection")
P("A normal User ID input of 1 returned one user record. The test input ' OR '1'='1 returned multiple user records. This demonstrates that the application accepted an injected SQL condition that evaluated as true. Burp Suite HTTP history captured the corresponding request and response.")

SH("18.2 Reflected Cross-Site Scripting")
P("The test payload was &lt;script&gt;alert('XSS')&lt;/script&gt;. The application reflected the injected script in its HTTP response, and the browser executed it, displaying a JavaScript alert. Burp Suite captured the URL-encoded payload and corresponding response.")

SH("18.3 Evidence References")
P("SQL Injection: 06_Screenshots/E010_dvwa_sql_injection.png and 06_Screenshots/E012_burp_sqli_request_response.png.")
P("Reflected XSS: 06_Screenshots/E013_dvwa_reflected_xss.png and 06_Screenshots/E014_burp_xss_request_response.png.")
P("Additional request evidence: 06_Screenshots/E010_burp_dvwa_login_post.png.")

SH("18.4 Limitations")
P("These tests were performed with DVWA at Low security. They demonstrate the relevant vulnerabilities in the intentionally vulnerable training application. No CVSS score has been assigned to these demonstrations, and they are not counted as additional infrastructure vulnerabilities on the target.")

page()
doc = SimpleDocTemplate(
    OUT, pagesize=A4,
    rightMargin=2*cm, leftMargin=2*cm,
    topMargin=1.8*cm, bottomMargin=1.8*cm,
    title="Cybersecurity Assessment Report",
    author="Academic Security Assessment"
)
doc.build(story, onFirstPage=footer, onLaterPages=footer)

print("PDF CREATED:", OUT)
print("SIZE:", os.path.getsize(OUT), "bytes")
