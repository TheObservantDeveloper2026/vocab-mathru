# -*- coding: utf-8 -*-
"""软考信息安全工程师英语卡片集构建脚本
数据源: 桌面《软考信息安全工程师_英语背诵手册.pdf》
输出: cissp_cards/ 目录 (index.html + cissp.apkg + data.json)
"""
import json
import random
import urllib.request
import urllib.parse
from pathlib import Path
from string import Template

BASE = Path(__file__).parent
OUT_DIR = BASE / "cissp_cards"
OUT_DIR.mkdir(exist_ok=True)

# ---------- 卡片数据（手工编）----------
# 分组按 PDF 6 大模块拆为 14 个子组，每组约 20-40 卡
# en = 英文头词/词组；zh = 中文释义（可含<br>分行）；group = 分组标签

CARDS = []  # list of (en, zh, group)

def g(group_name):
    """返回一个 append 闭包，省略每次写 group 参数"""
    def _add(en, zh):
        CARDS.append((en, zh, group_name))
    return _add

# ===== G01 网络基础与协议 =====
a = g("G01 网络基础与协议")
a("network", "网络<br>networking 网络化；subnetwork 子网；network topology 网络拓扑")
a("bandwidth", "带宽<br>broadband 宽带；baseband 基带；scalable 可扩展的")
a("throughput", "吞吐量<br>goodput 有效吞吐量")
a("latency", "时延、延迟<br>delay 延迟；jitter 抖动；propagation delay 传播时延")
a("packet", "数据包<br>frame 帧（数据链路层）；datagram 数据报；segment 报文段")
a("protocol", "协议<br>protocol stack 协议栈；protocol suite 协议族")
a("topology", "拓扑结构<br>star / bus / ring / mesh 拓扑；physical topology 物理拓扑")
a("segment", "网段、分段<br>segmentation 分段；network segment 网段")
a("gateway", "网关<br>default gateway 默认网关")
a("interface", "接口<br>interfacing 接口对接；interface card 网卡")
a("node", "节点<br>host 主机；peer 对等端；end node 终端节点")
a("medium", "传输介质<br>transmission medium 传输介质；wired / wireless 有线/无线")
a("unicast", "单播")
a("multicast", "多播<br>multicast group 组播组")
a("broadcast", "广播")

# ===== G02 协议与分层 =====
a = g("G02 协议与分层")
a("TCP", "Transmission Control Protocol 传输控制协议<br>面向连接、可靠 reliable")
a("UDP", "User Datagram Protocol 用户数据报协议<br>无连接、尽力而为 best-effort")
a("IP", "Internet Protocol 网际协议<br>无连接、不可靠；best-effort delivery")
a("HTTP", "超文本传输协议 hypertext transfer protocol")
a("HTTPS", "加密版超文本传输协议<br>secure 安全的；基于 TLS/SSL")
a("FTP", "File Transfer Protocol 文件传输协议")
a("TFTP", "Trivial FTP 简单文件传输协议")
a("SFTP", "SSH File Transfer Protocol<br>走 SSH 加密；upload / download")
a("DNS", "Domain Name System 域名系统<br>resolve 解析；name resolution 名称解析")
a("DHCP", "Dynamic Host Configuration Protocol<br>动态主机配置协议；address lease 地址租约")
a("SMTP", "Simple Mail Transfer Protocol 简单邮件传输协议")
a("POP3", "Post Office Protocol v3 邮局协议 v3")
a("IMAP", "Internet Message Access Protocol<br>互联网消息访问协议；mail server 邮件服务器")
a("SNMP", "Simple Network Management Protocol<br>简单网络管理协议；MIB 管理信息库；trap 陷阱告警")
a("Telnet", "远程登录（明文，已过时）<br>shell 终端；remote login 远程登录")
a("SSH", "Secure Shell 安全外壳<br>encrypted 加密的；remote login 远程登录")
a("PPP", "Point-to-Point Protocol 点对点协议")
a("PPTP", "Point-to-Point Tunneling Protocol<br>点对点隧道协议；tunnel 隧道")
a("L2TP", "Layer 2 Tunneling Protocol<br>第二层隧道协议；encapsulation 封装")
a("ARP", "Address Resolution Protocol 地址解析协议<br>ARP spoofing 地址解析欺骗")
a("ICMP", "Internet Control Message Protocol<br>互联网控制报文协议；ping / traceroute；echo request 回显请求")

# ===== G03 网络设备与互联 =====
a = g("G03 网络设备与互联")
a("router", "路由器<br>route 路由；routing table 路由表；hop 跳")
a("switch", "交换机<br>switching 交换；VLAN 虚拟局域网；managed switch 网管型交换机")
a("bridge", "网桥")
a("repeater", "中继器")
a("hub", "集线器<br>collision 碰撞（共享带宽）")
a("firewall", "防火墙<br>packet filtering 包过滤；stateful 有状态；NGFW 下一代防火墙")
a("modem", "调制解调器")
a("transceiver", "收发器<br>transmit 发送；receive 接收")
a("load balancer", "负载均衡器<br>distribute 分发；balancing 均衡")
a("proxy server", "代理服务器<br>forward 转发；cache 缓存；reverse proxy 反向代理")
a("VPN", "Virtual Private Network 虚拟专用网络<br>tunnel / encrypt / remote access 远程接入")
a("DMZ", "Demilitarized Zone 非军事区、隔离区<br>expose 对外暴露；isolated 隔离的")
a("NAT", "Network Address Translation 网络地址转换<br>private address 私有地址；port mapping 端口映射")
a("configure", "配置")
a("deploy", "部署")
a("monitor", "监控")

# ===== G04 网络攻击与防护 =====
a = g("G04 网络攻击与防护")
a("eavesdropping", "窃听<br>tap 窃听器；wiretap 窃听")
a("sniffing", "嗅探<br>capture 抓包；promiscuous mode 混杂模式")
a("spoofing", "欺骗<br>masquerade 冒充；identity theft 身份盗用")
a("phishing", "网络钓鱼<br>lure 引诱；malicious 恶意的；spear phishing 鱼叉钓鱼")
a("smurf attack", "Smurf 攻击<br>amplification 放大攻击")
a("DoS", "Denial of Service 拒绝服务攻击<br>flood 洪泛；overwhelm 使不堪重负")
a("DDoS", "Distributed Denial of Service<br>分布式拒绝服务攻击")
a("man-in-the-middle", "中间人攻击<br>intercept 截获；eavesdrop 偷听")
a("replay attack", "重放攻击<br>replay 重放；nonce 随机数（防重放）")
a("brute force", "暴力破解<br>dictionary attack 字典攻击；crack 破解")
a("privilege escalation", "权限提升<br>escalate 提升；root 超级用户；vertical / horizontal 垂直/水平")
a("ARP spoofing", "ARP 欺骗<br>man-in-the-middle 攻击的一种实现")
a("session hijacking", "会话劫持<br>hijack 劫持；token 令牌")

# ===== G05 密码学基本术语 =====
a = g("G05 密码学基本术语")
a("plaintext", "明文<br>in plaintext 以明文形式存储")
a("cleartext", "明文（同 plaintext）")
a("ciphertext", "密文<br>decrypt 解密后得到 plaintext")
a("cryptogram", "密文")
a("encryption", "加密<br>decryption 解密；encrypt A with B 用B 加密 A")
a("decryption", "解密")
a("cipher", "密码、算法<br>ciphertext 密文；key 密钥")
a("algorithm", "算法")
a("key", "密钥<br>key length 密钥长度；key space 密钥空间；key management 密钥管理")
a("known-plaintext attack", "已知明文攻击")
a("chosen-plaintext attack", "选择明文攻击")
a("cryptanalysis", "密码分析<br>break / crack the cipher 破译")
a("cryptography", "密码学<br>cryptographic 密码学的；hash 摘要")
a("plaintext space", "明文空间<br>entropy 熵；random 随机")
a("key space", "密钥空间<br>entropy 熵；random 随机")

# ===== G06 密码学算法与机制 =====
a = g("G06 密码学算法与机制")
a("DES", "Data Encryption Standard 数据加密标准<br>56-bit key；block cipher 分组密码")
a("3DES", "Triple DES 三重 DES<br>已不建议用于新系统")
a("AES", "Advanced Encryption Standard 高级加密标准<br>128/192/256-bit key；substitution 替换")
a("RSA", "非对称算法<br>public key 公钥；private key 私钥；modulo 取模")
a("ECC", "Elliptic Curve Cryptography 椭圆曲线密码<br>digital signature 数字签名")
a("hash", "哈希、消息摘要<br>fixed-length 定长输出；collision 碰撞")
a("message digest", "消息摘要（同 hash）")
a("MD5", "摘要算法<br>已被攻破，不再安全")
a("SHA-1", "安全哈希算法第 1 版<br>已被攻破")
a("SHA-256", "SHA-2（256 位）<br>当前主流安全摘要")
a("digital signature", "数字签名<br>sign 签名；verify 验证；integrity 完整性")
a("certificate", "证书<br>issue a certificate 颁发；revoke 吊销")
a("CA", "Certificate Authority 认证机构")
a("PKI", "Public Key Infrastructure 公钥基础设施<br>trust anchor 信任锚；certificate chain 证书链")
a("key exchange", "密钥交换<br>Diffie-Hellman；shared secret 共享密钥")
a("digital envelope", "数字信封<br>hybrid encryption 混合加密")
a("one-time pad", "一次一密<br>perfect secrecy 完全保密（理论最安全）")
a("salting", "加盐<br>rainbow table 彩虹表（对应防护）")
a("peppering", "加胡椒")
a("steganography", "信息隐藏、隐写术<br>watermark 水印；conceal 隐藏")

# ===== G07 密码学易错辨析 =====
a = g("G07 密码学易错辨析")
a("encryption vs encoding", "加密需密钥、属安全控制；编码(encoding)只是格式转换如 Base64，无安全性")
a("hashing vs encryption", "哈希单向不可逆；加密双向往返")
a("symmetric vs asymmetric", "对称：同一密钥加解密，速度快；非对称：公钥加密私钥解密，慢但解决密钥分发")
a("confidentiality vs integrity", "保密性 = 不被看到；完整性 = 不被篡改（用哈希 / 签名实现）")
a("authentication vs authorization", "认证 Authentication = 你是谁；授权 Authorization = 你能做什么")
a("non-repudiation", "抗抵赖 / 不可否认性<br>靠数字签名实现")

# ===== G08 操作系统 =====
a = g("G08 操作系统")
a("process", "进程<br>create / terminate a process")
a("thread", "线程<br>multithreading 多线程")
a("scheduling", "调度<br>scheduler 调度器；preemptive 抢占式；round-robin 时间片轮转")
a("deadlock", "死锁<br>avoidance / prevention 避免 / 预防；starvation 饥饿")
a("mutex", "互斥量<br>mutual exclusion 互斥；race condition 竞争条件")
a("semaphore", "信号量<br>mutual exclusion 互斥；race condition 竞争条件")
a("virtual memory", "虚拟内存<br>page fault 缺页；swap 交换；paging 分页")
a("file system", "文件系统<br>mount 挂载；permission / access control 权限控制")
a("root", "超级用户<br>least privilege 最小权限")
a("superuser", "超级用户")
a("administrator", "管理员")
a("system call", "系统调用<br>user mode vs. kernel mode 用户态与内核态")
a("log", "日志<br>log retention 日志留存；tamper-proof 防篡改")
a("audit trail", "审计轨迹<br>tamper-proof 防篡改")
a("buffer", "缓冲区<br>flush 刷写；overflow 溢出")
a("cache", "缓存<br>flush 刷写")

# ===== G09 数据库 =====
a = g("G09 数据库")
a("database", "数据库<br>relational / NoSQL；DBMS 数据库管理系统")
a("DBMS", "Database Management System 数据库管理系统")
a("primary key", "主键<br>constraint 约束；integrity 完整性")
a("foreign key", "外键<br>constraint 约束")
a("index", "索引<br>query optimizer 查询优化器")
a("view", "视图")
a("stored procedure", "存储过程")
a("transaction", "事务<br>ACID；atomicity 原子性；durability 持久性；isolation 隔离性")
a("commit", "提交<br>isolation level 隔离级别")
a("rollback", "回滚<br>isolation level 隔离级别")
a("SQL injection", "SQL 注入<br>parameterized statement 参数化查询（首选防护）")
a("parameterized statement", "参数化查询<br>SQL 注入首选防护")
a("backup", "备份<br>full / incremental backup 全量 / 增量备份")
a("restore", "恢复<br>disaster recovery 灾难恢复")
a("concurrency control", "并发控制<br>lock 锁；timestamp 时间戳")
a("data warehouse", "数据仓库<br>ETL 抽取转换加载")
a("data mining", "数据挖掘<br>ETL 抽取转换加载")
a("privilege", "权限<br>grant / revoke 授予 / 撤销")
a("role", "角色<br>grant / revoke 授予 / 撤销")

# ===== G10 安全技术与攻防 =====
a = g("G10 安全技术与攻防")
a("access control", "访问控制<br>DAC / MAC / RBAC；least privilege 最小权限")
a("DAC", "Discretionary Access Control 自主访问控制")
a("MAC", "Mandatory Access Control 强制访问控制")
a("RBAC", "Role-Based Access Control 基于角色的访问控制")
a("least privilege", "最小权限")
a("authentication", "认证<br>password / token / biometric 生物识别")
a("biometrics", "生物特征<br>fingerprint 指纹；iris 虹膜；face recognition 人脸识别")
a("fingerprint", "指纹（生物识别）")
a("iris", "虹膜")
a("face recognition", "人脸识别")
a("IDS", "Intrusion Detection System 入侵检测系统<br>signature-based 基于特征；anomaly-based 基于异常")
a("IPS", "Intrusion Prevention System 入侵防御系统")
a("false positive", "误报<br>trade-off 权衡")
a("false negative", "漏报<br>trade-off 权衡")
a("antivirus", "防病毒<br>quarantine 隔离；scan 扫描；update 升级")
a("SIEM", "Security Information and Event Management<br>安全信息与事件管理；log aggregation 日志聚合；alert 告警")
a("penetration test", "渗透测试<br>white box / black box 白盒 / 黑盒")
a("vulnerability assessment", "漏洞评估<br>scan 扫描；report 报告；rate 评级")
a("hardening", "加固<br>baseline 基线配置；benchmark 基准")
a("disaster recovery", "灾难恢复<br>failover 故障切换；hot site 热点站")
a("business continuity", "业务连续性<br>failover 故障切换；hot site 热点站")
a("asset", "资产")
a("threat", "威胁")
a("vulnerability", "脆弱性")
a("impact", "影响<br>risk assessment 风险评估")
a("risk assessment", "风险评估<br>asset / threat / vulnerability / impact 四要素")
a("residual risk", "剩余风险<br>risk mitigation 风险缓解；risk acceptance 风险接受")
a("risk mitigation", "风险缓解")
a("risk acceptance", "风险接受")

# ===== G11 攻防技术 =====
a = g("G11 攻防技术")
a("scan", "扫描<br>port scan 端口扫描；vulnerability scan 漏洞扫描")
a("port scan", "端口扫描")
a("exploit", "利用（漏洞）<br>exploit a flaw；exploit kit 利用工具包")
a("payload", "载荷<br>malicious payload 恶意载荷")
a("backdoor", "后门")
a("trojan", "木马")
a("worm", "蠕虫<br>self-replicate 自我复制")
a("rootkit", "Rootkit（内核级后门）")
a("zero-day exploit", "零日漏洞利用<br>unknown / unpatched 未知 / 未修补")
a("ransomware", "勒索软件<br>encrypt files for ransom 加密文件索要赎金")
a("APT", "Advanced Persistent Threat 高级持续性威胁<br>long-term targeted attack 长期定向攻击")
a("social engineering", "社会工程<br>pretext 借口；impersonate 冒充")
a("attack surface", "攻击面<br>reduce the attack surface 缩小攻击面")
a("attack vector", "攻击途径<br>reduce the attack surface 缩小攻击面")
a("defense in depth", "纵深防御<br>layered protection 分层防护")
a("threat intelligence", "威胁情报<br>indicator of compromise (IoC) 失陷指标")
a("honeypot", "蜜罐<br>decoy 诱饵；trap 陷阱")
a("data exfiltration", "数据外泄")
a("contain eradicate recover", "事件处置三阶段：遏制、根除、恢复")

# ===== G12 项目管理与法规固定搭配 =====
a = g("G12 项目管理与法规固定搭配")
a("be responsible for", "负责")
a("be accountable to", "对（某人）负责、汇报<br>对上级汇报用 accountable to")
a("in accordance with", "依照、符合<br>in compliance with ISO/IEC 27001")
a("in compliance with", "依照、符合")
a("in terms of", "就⋯而言<br>in terms of performance 就性能而言")
a("with respect to", "就⋯而言")
a("with regard to", "关于")
a("be subject to", "受⋯约束；易遭受")
a("prior to", "在⋯之前")
a("subsequent to", "在⋯之后")
a("be aware of", "意识到")
a("take into consideration", "把⋯纳入考虑")
a("carry out", "执行、开展")
a("conduct", "执行、开展")
a("perform", "执行、开展")
a("implement", "实施")
a("enforce", "强制执行")
a("comply with", "遵守（法规、标准）")
a("be susceptible to", "易受⋯影响")
a("be vulnerable to", "易受⋯影响")
a("on a regular basis", "定期地")
a("routinely", "定期地")
a("in the long run", "长期来看")
a("in the short term", "短期来看")
a("as far as ... is concerned", "就⋯而言")
a("abide by", "遵守（法规、标准）<br>abide by the law")
a("be contingent upon", "取决于、以⋯为条件")
a("play a key role in", "在⋯中起关键作用")

# ===== G13 标准与法规 =====
a = g("G13 标准与法规")
a("ISO/IEC 27001", "信息安全管理体系要求 ISMS<br>in accordance with ISO/IEC 27001")
a("ISO/IEC 27002", "信息安全控制实践指南")
a("ISO/IEC 27000", "信息安全管理体系词汇")
a("ISO/IEC 27701", "隐私信息管理体系 PIMS")
a("GB/T 22239", "网络安全等级保护基本要求")
a("GB/T 25070", "网络安全等级保护安全设计技术要求")
a("Cybersecurity Law", "网络安全法")
a("Data Security Law", "数据安全法")
a("PIPL", "Personal Information Protection Law 个人信息保护法")
a("Cryptography Law", "密码法")
a("critical information infrastructure", "关键信息基础设施 CII")
a("classified protection", "等级保护 MLPS")
a("regulation", "法规")
a("statute", "成文法")
a("compliance", "合规")
a("non-compliance", "违规")
a("data controller", "数据控制者")
a("data processor", "数据处理者")
a("personal information", "个人信息<br>sensitive personal information 敏感个人信息")
a("cross-border data transfer", "数据跨境传输")
a("incident", "事件")
a("breach", "泄露（数据 breaches）")
a("rectification", "整改")
a("remediation", "整改")
a("penalties", "处罚")
a("fines", "罚款")

# ===== G14 高频缩写 =====
a = g("G14 高频缩写")
a("AAA", "Authentication, Authorization and Accounting<br>认证、授权、计费")
a("ACL", "Access Control List<br>访问控制列表")
a("AES", "Advanced Encryption Standard<br>高级加密标准")
a("AV", "Antivirus<br>防病毒")
a("CIA", "Confidentiality, Integrity, Availability<br>保密性、完整性、可用性")
a("DLP", "Data Loss Prevention<br>数据防泄漏")
a("DDoS", "Distributed Denial of Service<br>分布式拒绝服务")
a("IKE", "Internet Key Exchange<br>互联网密钥交换")
a("IPSec", "Internet Protocol Security<br>网络层加密协议")
a("NAT", "Network Address Translation<br>网络地址转换")
a("OSI", "Open Systems Interconnection<br>开放系统互连（7 层模型）")
a("RADIUS", "Remote Authentication Dial-In User Service<br>远程认证拨号用户服务")
a("SAN", "Storage Area Network<br>存储区域网")
a("NAS", "Network Attached Storage<br>网络附加存储")
a("SSL", "Secure Sockets Layer<br>安全套接层（已过时，用 TLS）")
a("TLS", "Transport Layer Security<br>传输层安全")
a("SSO", "Single Sign-On<br>单点登录")
a("XSS", "Cross-Site Scripting<br>跨站脚本")
a("CSRF", "Cross-Site Request Forgery<br>跨站请求伪造")
a("SQLi", "SQL Injection<br>SQL 注入")
a("RPO", "Recovery Point Objective<br>恢复点目标")
a("RTO", "Recovery Time Objective<br>恢复时间目标")
a("3-2-1 principle", "备份原则：3 份副本、2 种介质、1 份异地 offsite")

# ===== G15 写作模板句 =====
a = g("G15 写作模板句")
a("This paper describes", "本文描述了⋯（论文开篇）<br>This paper describes / outlines / analyzes ⋯")
a("X refers to", "X 指的是⋯ / X is defined as ⋯<br>定义与背景")
a("With the rapid development of", "随着⋯的快速发展<br>With the rapid development of information technology")
a("Compared with A, B enjoys", "与 A 相比，B 具有⋯优势<br>Compared with A, B enjoys the advantages of ⋯")
a("In order to ensure", "为了确保⋯（安全设计）<br>In order to ensure the confidentiality, integrity and availability of the data")
a("The solution complies with", "该解决方案符合⋯（合规）<br>The solution complies with the requirements of GB/T 22239 and ISO/IEC 27001")
a("It is imperative to do", "做某事势在必行（论文建议句）")
a("it is suggested that", "建议⋯<br>It is suggested that ⋯ / It is advisable to ⋯")
a("Measures should be taken to", "应采取措施来⋯")
a("in accordance with the principle of least privilege", "依照最小权限原则（安全设计常用）")
a("play a key role in risk management", "在风险管理中起关键作用")
a("the reasons are as follows", "原因如下（论文列举）")
a("in the wild", "在真实环境中")
a("proof-of-concept", "概念验证 PoC")

print(f"total cards: {len(CARDS)}")
from collections import Counter
groups = Counter(c[2] for c in CARDS)
for g in sorted(groups):
    print(f"  {g}: {groups[g]}")

# ---------- 数据文件 ----------
# 加 audio 字段占位（attach_audio.py 会根据 audio_index.json 填入）
def sanitize(en):
    s = en.lower().strip()
    s = __import__('re').sub(r"[^a-z0-9]+", "_", s)
    s = __import__('re').sub(r"_+", "_", s).strip("_")
    return (s[:60] or "item")

import os
AUDIO_DIR = BASE / "audio"
INDEX_FILE = AUDIO_DIR / "audio_index.json"
if INDEX_FILE.exists():
    idx = json.loads(INDEX_FILE.read_text(encoding="utf-8"))
else:
    idx = {}

data = []
for en, zh, group in CARDS:
    path = f"audio/{sanitize(en)}.mp3"
    # 物理文件存在才挂 audio
    if (BASE / path).exists():
        audio = path
        idx[en] = path
    else:
        audio = ""
    data.append({"en": en, "zh": zh, "group": group, "ipa": "", "audio": audio})

# ---------- IPA ----------
IPA_CACHE = json.loads((BASE / "phonetics.json").read_text(encoding="utf-8")) if (BASE / "phonetics.json").exists() else {}
LETTER_IPA = {
    'a': 'eɪ', 'b': 'biː', 'c': 'siː', 'd': 'diː', 'e': 'iː', 'f': 'ef',
    'g': 'dʒiː', 'h': 'eɪtʃ', 'i': 'aɪ', 'j': 'dʒeɪ', 'k': 'keɪ', 'l': 'el',
    'm': 'em', 'n': 'en', 'o': 'oʊ', 'p': 'piː', 'q': 'kjuː', 'r': 'ɑːr',
    's': 'es', 't': 'tiː', 'u': 'juː', 'v': 'viː', 'w': 'ˈdʌbəljuː',
    'x': 'eks', 'y': 'waɪ', 'z': 'ziː',
}
def token_letters(tok):
    import re
    if re.fullmatch(r"[A-Za-z]{2,}", tok) and tok.isupper():
        return '/' + ' '.join(LETTER_IPA[c.lower()] for c in tok) + '/'
    return None

for d in data:
    toks = __import__('re').findall(r"[A-Za-z0-9.]+", d["en"].replace('...', ' '))
    parts = []
    for tok in toks:
        key = 'w:' + tok.lower()
        ipa = IPA_CACHE.get(key) or token_letters(tok)
        if ipa:
            parts.append(ipa)
    d["ipa"] = ' '.join(parts)

# ---------- 写 data.json ----------
(OUT_DIR / "cissp_data.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"data written: {len(data)} cards")

# ---------- 生成 MP3 ----------
todo_audio = [(d["en"], f"audio/{sanitize(d['en'])}.mp3") for d in data if not d["audio"]]
todo_audio = [(en, p) for en, p in todo_audio if not (BASE / p).exists()]
print(f"audio files to generate: {len(todo_audio)}")

if todo_audio:
    from gtts import gTTS
    for i, (en, p) in enumerate(todo_audio):
        full = BASE / p
        full.parent.mkdir(exist_ok=True)
        try:
            tts = gTTS(en, lang="en", tld="co.uk")
            tts.save(str(full))
            idx[en] = p
        except Exception as e:
            print(f"  FAIL: {en[:40]}: {e}")
        if (i + 1) % 50 == 0:
            print(f"  ... {i+1}/{len(todo_audio)}", flush=True)
    print(f"audio generated: {len(todo_audio)}", flush=True)
    # 重新 attach audio
    for d in data:
        p = f"audio/{sanitize(d['en'])}.mp3"
        if (BASE / p).exists():
            d["audio"] = p
    (OUT_DIR / "cissp_data.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")

# ---------- 写 audio_index.json ----------
INDEX_FILE.write_text(json.dumps(idx, ensure_ascii=False, indent=0), encoding="utf-8")

# ---------- 构建网页 ----------
TEMPLATE = (BASE / "template.html").read_text(encoding="utf-8")

# 收集数据 JSON
with open(OUT_DIR / "cissp_data.json", "r", encoding="utf-8") as f:
    data_for_page = json.load(f)
DATA_JSON = json.dumps(data_for_page, ensure_ascii=False)

page = (TEMPLATE
    .replace('const DATA = JSON.parse(document.getElementById(\'data\').textContent);',
             'const DATA = ' + DATA_JSON + ';')
    .replace("const KNOWN_KEY = 'vc_known';", "const KNOWN_KEY = 'ci_known';")
    .replace("const WRONG_KEY = 'vc_wrong';", "const WRONG_KEY = 'ci_wrong';")
    .replace("<title>英语词汇卡 | Vocabulary Cards</title>",
             "<title>软考信息安全工程师 · 英语背诵手册</title>")
    .replace("<h1>英语词汇卡 <small>点击卡片 · 看英文想中文</small></h1>",
             "<h1>信息安全工程师英语 <small>点击卡片 · 看英文想中文</small></h1>")
    .replace("<footer>答错自动收录错题本 · 在错题本答对后消除 · 数据保存在本地浏览器</footer>",
             "<footer>软考中级信息安全工程师 · 英语术语背诵手册 · 答错自动收录错题本</footer>")
)

(OUT_DIR / "index.html").write_text(page, encoding="utf-8")
print("index.html written")

# ---------- 复制 audio/ 到 cissp_cards/ ----------
import shutil
AUDIO_OUT = OUT_DIR / "audio"
if AUDIO_OUT.exists():
    shutil.rmtree(AUDIO_OUT)
shutil.copytree(AUDIO_DIR, AUDIO_OUT)
print("audio/ copied")

# ---------- 构建 Anki apkg ----------
try:
    import genanki
    MODEL = genanki.Model(
        1846213053,
        "信息安全工程师英语（英文→中文）",
        fields=[{"name": "英文"}, {"name": "中文"}, {"name": "分组"}],
        templates=[{
            "name": "Card 1",
            "qfmt": '<div style="font-size:26px;font-weight:700;white-space:pre-wrap;">{{英文}}</div>',
            "afmt": '{{FrontSide}}<hr id="answer"><div style="font-size:22px;color:#4f6ef7;font-weight:600;white-space:pre-wrap;">{{中文}}</div>',
        }],
    )
    deck = genanki.Deck(2059400117, "软考信息安全工程师 · 英语背诵手册")
    IPA_STYLE = ' style="font-size:14px;color:#6b7280;font-weight:400;margin-top:6px"'
    for d in data_for_page:
        en_field = d["en"] + (f"<div{IPA_STYLE}>{d['ipa']}</div>" if d.get("ipa") else "")
        deck.add_note(genanki.Note(
            model=MODEL,
            fields=[en_field, d["zh"], d["group"]],
            tags=[d["group"].split()[0]],
            guid=genanki.guid_for("cissp::" + d["en"]),
        ))
    genanki.Package(deck).write_to_file(str(OUT_DIR / "信息安全工程师英语背诵.apkg"))
    print("apkg written")
except ImportError:
    print("genanki not installed, skipping apkg")

print("DONE")
