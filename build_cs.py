# -*- coding: utf-8 -*-
"""计算机英语卡片集构建脚本
数据源: 桌面《计算机自学英语术语手册.pdf》
输出: cs_cards/ 目录 (index.html + apkg + data.json)
"""
import json, re, shutil
from pathlib import Path

BASE = Path(__file__).parent
OUT_DIR = BASE / "cs_cards"
OUT_DIR.mkdir(exist_ok=True)

CARDS = []

def g(group_name):
    def _add(en, zh):
        CARDS.append((en, zh, group_name))
    return _add

# ============================================================
# G01 编程语言与代码阅读 (Programming Languages)
# ============================================================
a = g("G01 编程语言与代码阅读")
a("variable", "变量<br>a local variable 局部变量；global variable 全局变量；scope 作用域")
a("constant", "常量<br>a symbolic constant 符号常量")
a("data type", "数据类型<br>primitive type 基本类型；user-defined type 用户自定义类型")
a("declaration vs. definition", "声明 vs. 定义<br>declare 声明只告知类型，define 才分配空间")
a("assignment", "赋值<br>assignment operator 赋值运算符；chained assignment 链式赋值")
a("initialization", "初始化<br>initialize 初始化；zero-initialized 零初始化")
a("type conversion", "类型转换<br>implicit cast 隐式转换；explicit cast 显式转换")
a("overflow vs. underflow", "上溢 vs. 下溢<br>integer overflow 整数溢出")
a("integer division", "整除<br>a / b yields integer division")
a("truncation", "截断<br>float to int truncation 浮点转整数的截断")
a("literal", "字面量<br>integer literal 整型字面量；string literal 字符串字面量")
a("identifier", "标识符<br>a valid identifier 合法的标识符")
a("branch", "分支<br>a conditional branch 条件分支；branch prediction 分支预测")
a("loop", "循环<br>nested loop 嵌套循环；loop invariant 循环不变量")
a("recursion", "递归<br>recursive call 递归调用；base case 递归终止条件")
a("iterate / iteration", "迭代<br>iterate over 遍历；iterator 迭代器")
a("jump / goto", "跳转<br>unconditional jump 无条件跳转")
a("terminate", "终止<br>terminate the program 终止程序")
a("function / subroutine", "函数 / 子程序<br>call a function 调用函数")
a("argument vs. parameter", "实参 vs. 形参<br>pass by value 按值传参；pass by reference 按引用传参")
a("return value", "返回值<br>return -1 on error 出错返回 -1")
a("void", "空 / 无返回值<br>a void function 无返回值函数")
a("side effect", "副作用<br>a function with side effects 有副作用的函数")
a("pointer / address-of operator", "指针 / 取地址符<br>& 取地址，* 解引用 dereference")
a("dereference", "解引用<br>dereference a pointer 解引用指针")
a("array vs. linked list", "数组 vs. 链表<br>contiguous memory 连续内存")
a("struct / record", "结构体 / 记录<br>a struct member 结构体成员")
a("union", "联合体<br>share the same memory 共享同一块内存")
a("bit field", "位域<br>bit-packed field 位打包字段")
a("pointer arithmetic", "指针运算<br>p + 1 前进一个元素")
a("memory leak", "内存泄漏<br>leak memory 泄漏内存；free / delete 释放")
a("segmentation fault", "段错误<br>access invalid memory 访问非法内存")
a("header file / library", "头文件 / 库<br>#include；link against a library 链接库")
a("object-oriented (OOP)", "面向对象<br>encapsulation / inheritance / polymorphism 三大特性")
a("inheritance / override / overload", "继承 / 重写 / 重载<br>override 运行时多态；overload 编译期多态")
a("interface / abstract class", "接口 / 抽象类<br>a class implements an interface 类实现接口")
a("exception handling", "异常处理<br>throw / try / catch / finally")
a("garbage collection", "垃圾回收<br>garbage collector 垃圾收集器")
a("list comprehension", "列表推导式<br>a Python list comprehension")
a("slicing", "切片<br>a[1:5] 取下标 1~4 的子序列")
a("mutable / immutable", "可变 / 不可变<br>strings are immutable in Python")
a("dynamic typing / static typing", "动态类型 / 静态类型<br>duck typing 鸭子类型")
a("idempotent", "幂等的<br>an idempotent operation 幂等操作")

# ============================================================
# G02 数据结构与算法 (Data Structures & Algorithms)
# ============================================================
a = g("G02 数据结构与算法")
a("linear data structure", "线性数据结构<br>array, linked list, stack, queue")
a("stack", "栈<br>LIFO 后进先出；push / pop")
a("queue", "队列<br>FIFO 先进先出；enqueue / dequeue")
a("circular queue", "循环队列<br>wrap around 回绕")
a("deque", "双端队列 double-ended queue<br>两端可插入删除")
a("priority queue", "优先队列<br>implemented by a heap 用堆实现")
a("linked list", "链表<br>singly / doubly linked list 单/双向链表")
a("head / tail node", "头结点 / 尾结点<br>NULL-terminated list 空指针结尾")
a("tree", "树<br>root 根；leaf 叶子；height 高度；depth 深度")
a("binary tree / BST", "二叉树 / 二叉搜索树<br>inorder traversal 中序遍历")
a("balanced tree", "平衡树<br>AVL / red-black tree 红黑树")
a("heap", "堆<br>min-heap / max-heap 最小/最大堆")
a("graph", "图<br>vertex 顶点；edge 边；adjacency matrix 邻接矩阵")
a("spanning tree", "生成树<br>minimum spanning tree (MST) 最小生成树")
a("trie / prefix tree", "字典树 / 前缀树<br>prefix matching 前缀匹配")
a("hash table", "哈希表<br>hash function 哈希函数；collision 冲突")
a("traverse", "遍历<br>in-order / pre-order / post-order 中序/前序/后序")
a("breadth-first search (BFS)", "广度优先搜索<br>level-order 层序")
a("depth-first search (DFS)", "深度优先搜索")
a("time complexity", "时间复杂度<br>O(n), O(log n), O(1) 常数阶")
a("space complexity", "空间复杂度<br>auxiliary space 辅助空间")
a("worst / best / average case", "最坏 / 最好 / 平均情况<br>worst-case complexity")
a("big-O notation", "大 O 表示法<br>asymptotic analysis 渐进分析")
a("amortized analysis", "均摊分析<br>amortized cost 均摊代价")
a("divide and conquer", "分治法<br>divide the problem and conquer 划分并解决")
a("dynamic programming", "动态规划<br>overlapping subproblems 重叠子问题；optimal substructure 最优子结构")
a("greedy algorithm", "贪心算法<br>choose the best local choice 每次选局部最优")
a("recursion / backtracking", "递归 / 回溯<br>prune the search tree 剪枝")
a("two-pointer technique", "双指针技巧<br>linear time O(n)")
a("sliding window", "滑动窗口<br>maintain a window 维护窗口")
a("binary search", "二分查找<br>prerequisites: sorted array 前提：已排序")
a("bubble / insertion / selection sort", "冒泡 / 插入 / 选择排序<br>in-place 原地；stable 稳定")
a("quick sort / merge sort / heap sort", "快排 / 归并 / 堆排序<br>quick sort is in-place 快排是原地的")
a("hash function / collision", "哈希函数 / 冲突<br>separate chaining 链地址法；open addressing 开放寻址")
a("complexity vs. readability", "复杂度 vs. 可读性<br>a trade-off 取舍")
a("in-place", "原地<br>modify the input directly")
a("stable sort", "稳定排序<br>preserve relative order of equal elements")

# ============================================================
# G03 操作系统 (Operating Systems)
# ============================================================
a = g("G03 操作系统")
a("process / thread", "进程 / 线程<br>the current process 当前进程；spawn a process 创建进程")
a("program vs. process", "程序 vs. 进程<br>a program is a passive file 程序是静态文件")
a("context switch", "上下文切换<br>context switch overhead 上下文切换开销")
a("PCB (process control block)", "进程控制块<br>store the process state 保存进程状态")
a("scheduler / dispatch", "调度器 / 分派<br>schedule a process 调度进程")
a("preemptive / non-preemptive", "抢占式 / 非抢占式<br>preemptive multitasking 抢占式多任务")
a("blocking / wake up", "阻塞 / 唤醒<br>blocked on I/O 阻塞在 I/O 上")
a("semaphore / mutex / monitor", "信号量 / 互斥锁 / 管程<br>acquire / release 获取 / 释放")
a("race condition", "竞争条件<br>a race condition occurs 发生竞争")
a("deadlock / livelock / starvation", "死锁 / 活锁 / 饥饿<br>detect and avoid deadlock")
a("synchronization", "同步<br>mutual exclusion 互斥；synchronize access 同步访问")
a("thread-safe", "线程安全的<br>multi-threading 多线程")
a("fork / exec / join", "创建 / 执行 / 等待<br>POSIX 接口 fork-exec 模型")
a("daemon / orphan / zombie process", "守护 / 孤立 / 僵尸进程<br>zombie 已终止未被回收")
a("virtual memory", "虚拟内存<br>virtual address space 虚拟地址空间")
a("page / page frame / page table", "页 / 页框 / 页表<br>page fault 缺页异常")
a("paging vs. segmentation", "分页 vs. 分段<br>variable-size segments 变长分段")
a("demand paging", "请求分页<br>load on demand 按需调入")
a("TLB (translation lookaside buffer)", "快表<br>a TLB hit 快表命中")
a("allocation strategy", "分配策略<br>first fit / best fit / worst fit 首次/最佳/最差适应")
a("fragmentation (internal / external)", "内/外碎片<br>suffer from fragmentation")
a("swap / thrashing", "交换 / 抖动<br>swap out 换出；thrashing due to over-paging")
a("cache / hit rate", "缓存 / 命中率<br>a high cache hit rate 高缓存命中率")
a("locality of reference", "访问局部性<br>spatial / temporal locality 空间/时间局部性")
a("dangling pointer", "悬垂指针<br>free memory properly 正确释放内存")
a("write-back vs. write-through", "写回 vs. 直写<br>cache consistency 缓存一致性")
a("zero-copy", "零拷贝<br>avoid copying data 避免数据拷贝")
a("memory mapping (mmap)", "内存映射<br>memory-mapped file 内存映射文件")
a("kernel", "内核<br>kernel space / user space 内核态/用户态")
a("interrupt / trap / system call", "中断 / 陷入 / 系统调用")

# ============================================================
# G04 计算机网络 (Computer Networks)
# ============================================================
a = g("G04 计算机网络")
a("layer / protocol stack", "层 / 协议栈<br>the OSI seven-layer model 七层模型")
a("encapsulation / decapsulation", "封装 / 解封装<br>encapsulate a payload 封装载荷")
a("PDU (protocol data unit)", "协议数据单元<br>bits / frames / packets / segments 比特/帧/包/段")
a("sender / receiver / intermediary", "发送方 / 接收方 / 中间节点<br>hop 跳")
a("bandwidth / throughput / latency", "带宽 / 吞吐量 / 时延<br>bandwidth-delay product")
a("connection-oriented / connectionless", "面向连接 / 无连接<br>establish a connection 建立连接")
a("reliable / unreliable", "可靠 / 不可靠<br>best-effort delivery 尽力而为投递")
a("multiplexing / demultiplexing", "多路复用 / 分用<br>time-division multiplexing 时分复用")
a("three-way handshake", "三次握手<br>SYN, SYN-ACK, ACK")
a("four-way teardown", "四次挥手<br>FIN, FIN-ACK 关闭连接")
a("flow control", "流量控制<br>sliding window 滑动窗口")
a("congestion control", "拥塞控制<br>slow start 慢启动；congestion avoidance 拥塞避免")
a("retransmission timeout (RTO)", "重传超时<br>fast retransmit 快重传")
a("URL (uniform resource locator)", "统一资源定位符<br>resolve a URL 解析 URL")
a("URI / URL / URN", "统一资源标识符 / 定位符 / 名称<br>a relative URL")
a("HTTP request / response", "HTTP 请求 / 响应<br>GET/POST/PUT/DELETE 方法")
a("status code", "状态码<br>200 OK；404 Not Found；500 Internal Server Error")
a("header / body / cookie", "报头 / 报体 / Cookie<br>a request header 请求头")
a("DNS resolution", "域名解析<br>a DNS record 资源记录（A/MX/CNAME）")
a("TLS handshake", "TLS 握手<br>certificate validation 证书校验")
a("proxy / reverse proxy / gateway", "代理 / 反向代理 / 网关<br>a caching proxy 缓存代理")
a("CDN", "内容分发网络<br>serve content from edge nodes")
a("load balancing", "负载均衡<br>round robin 轮询；least connection 最少连接")
a("WebSocket", "WebSocket<br>persistent bidirectional connection")
a("RESTful API", "REST 风格接口<br>idempotent operations 幂等操作")
a("serialization / deserialization", "序列化 / 反序列化<br>serialize an object 序列化对象")
a("packet loss", "丢包<br>round-trip time (RTT) 往返时延")
a("firewall", "防火墙<br>packet filtering 包过滤")
a("NAT (network address translation)", "网络地址转换")

# ============================================================
# G05 数据库 (Databases)
# ============================================================
a = g("G05 数据库")
a("SELECT / FROM / WHERE", "查询 / 从… / 条件<br>SELECT * FROM users WHERE age > 18;")
a("INSERT INTO ... VALUES", "插入<br>INSERT INTO t (a,b) VALUES (1,2);")
a("UPDATE ... SET", "更新<br>UPDATE t SET a=1 WHERE id=2;")
a("DELETE FROM", "删除<br>DELETE FROM t WHERE id=2;")
a("JOIN (INNER/LEFT/RIGHT/FULL)", "连接<br>JOIN t2 ON t1.id=t2.id")
a("GROUP BY / HAVING", "分组 / 分组后过滤<br>GROUP BY dept HAVING COUNT(*)>5")
a("ORDER BY (ASC/DESC)", "排序<br>ORDER BY time DESC")
a("LIMIT / OFFSET", "限制条数 / 偏移<br>LIMIT 10 OFFSET 20")
a("CREATE / DROP / ALTER", "创建 / 删除 / 修改<br>ALTER TABLE t ADD COLUMN c INT;")
a("INDEX / PRIMARY KEY / FOREIGN KEY", "索引 / 主键 / 外键<br>referential integrity 参照完整性")
a("DISTINCT", "去重<br>SELECT DISTINCT city FROM users;")
a("UNION / INTERSECT", "并集 / 交集<br>UNION ALL 不去重")
a("CASE WHEN", "条件表达式<br>CASE WHEN age>18 THEN ... END")
a("relation / tuple / attribute", "关系 / 元组 / 属性<br>a table is a relation")
a("schema", "模式 / 架构<br>database schema 设计")
a("normalization", "规范化<br>1NF / 2NF / 3NF；denormalization 反规范化")
a("candidate key / super key", "候选键 / 超键<br>a minimal super key 最小超键")
a("ACID", "事务四特性<br>atomicity 原子性；consistency 一致性；isolation 隔离性；durability 持久性")
a("commit / rollback", "提交 / 回滚<br>savepoint 保存点")
a("dirty read / non-repeatable read", "脏读 / 不可重复读<br>phantom read 幻读")
a("isolation level", "隔离级别<br>read committed 读已提交")
a("concurrency control", "并发控制<br>lock 锁；timestamp 时间戳；MVCC 多版本并发控制")
a("replication / sharding", "复制 / 分片<br>read replica 只读副本")
a("index / query plan", "索引 / 执行计划<br>the optimizer picks a plan 优化器选计划")
a("ACID vs. eventual consistency", "强一致 vs. 最终一致<br>NoSQL trade-off")

# ============================================================
# G06 编译原理与计算机组成 (Compilers & Architecture)
# ============================================================
a = g("G06 编译原理与计算机组成")
a("source code / object code", "源代码 / 目标代码<br>compile: source → object")
a("compiler / interpreter", "编译器 / 解释器<br>interpret line by line 逐行解释")
a("lexer / tokenizer", "词法分析器<br>tokenize 把字符流切成 token")
a("parser", "语法分析器<br>parse the grammar 分析语法")
a("symbol table", "符号表<br>look up an identifier 查标识符")
a("intermediate representation (IR)", "中间表示<br>three-address code 三地址码")
a("optimization", "优化<br>constant folding 常量折叠；dead code elimination 死代码消除")
a("code generation", "代码生成<br>emit machine code 生成机器码")
a("register allocation", "寄存器分配<br>spill to memory 溢出到内存")
a("linker / linker error", "链接器 / 链接错误<br>undefined reference 未定义引用")
a("grammar / BNF / EBNF", "文法 / 巴克斯-诺尔范式<br>a production rule 产生式")
a("AST (abstract syntax tree)", "抽象语法树<br>parse into an AST 解析成语法树")
a("static vs. dynamic binding", "静态绑定 vs. 动态绑定<br>late binding 后绑定")
a("bytecode / VM", "字节码 / 虚拟机<br>run on the JVM 在 JVM 上运行")
a("CPU / ALU / CU", "中央处理器 / 运算器 / 控制器<br>fetch-decode-execute 取指-译码-执行")
a("ISA (instruction set architecture)", "指令集体系结构<br>an instruction 指令；opcode 操作码")
a("register file", "寄存器堆<br>a word is 32 bits 一个字 32 位")
a("cache line / tag / dirty bit", "缓存行 / 标记 / 脏位<br>write hit 写命中")
a("RAM / ROM / SRAM / DRAM", "随机/只读存储器；静态/动态内存<br>volatile 易失的（RAM）")
a("pipeline", "流水线<br>pipeline hazard 流水线冒险；forwarding 转发")
a("branch prediction", "分支预测<br>misprediction 预测失败")
a("instruction cycle / clock", "指令周期 / 时钟<br>clock frequency 时钟频率")
a("I/O interface / controller", "输入输出接口 / 控制器<br>interrupt-driven I/O 中断驱动")
a("DMA", "直接存储器访问<br>transfer data without CPU involvement")
a("MMU (memory management unit)", "内存管理单元<br>address translation performed by the MMU")
a("endianness (big/little endian)", "大小端<br>byte order 字节序")
a("architecture / microarchitecture", "体系结构 / 微架构<br>same ISA, different design")

# ============================================================
# G07 软件工程 (Software Engineering)
# ============================================================
a = g("G07 软件工程")
a("implement", "实现<br>implement the module 实现模块")
a("refactor", "重构<br>refactor the code 重构代码（不改外部行为）")
a("debug / troubleshoot", "调试 / 排障<br>debug a bug 调试缺陷")
a("deploy / release", "部署 / 发布<br>deploy to production 部署到生产环境")
a("maintain", "维护<br>maintain the system 维护系统")
a("specify / document", "规定 / 编写文档<br>specify the requirements 明确需求")
a("validate vs. verify", "验证（对）vs. 校验（过程）<br>validate the input 校验输入")
a("estimate / schedule", "估算 / 排期<br>estimate the workload 估算工作量")
a("integrate", "集成<br>integrate modules 集成模块")
a("migrate", "迁移<br>migrate to a new platform 迁移到新平台")
a("scale out / scale up", "横向 / 纵向扩展<br>scale out with more nodes")
a("optimize", "优化<br>optimize for performance 为性能优化")
a("bug / defect / issue", "缺陷（三种叫法）<br>fix a bug 修复缺陷")
a("feature request", "特性请求<br>an enhancement 新功能")
a("code review", "代码评审<br>peer review 同级评审")
a("unit / integration test", "单元 / 集成测试<br>test coverage 测试覆盖率")
a("regression", "回归<br>regression test 回归测试")
a("version control", "版本控制<br>commit / merge / rebase")
a("branch / merge conflict", "分支 / 合并冲突<br>resolve a conflict 解决冲突")
a("continuous integration (CI)", "持续集成<br>build pipeline 构建流水线")
a("continuous delivery / deployment", "持续交付 / 部署<br>automated deployment")
a("technical debt", "技术债<br>pay off technical debt 偿还技术债")
a("legacy system", "遗留系统<br>migrate a legacy system")
a("scaffold / boilerplate", "脚手架 / 样板代码<br>generate boilerplate")
a("requirement traceability", "需求可追溯性<br>trace back to the requirement")

# ============================================================
# G08 人工智能与机器学习 (AI / ML)
# ============================================================
a = g("G08 人工智能与机器学习")
a("artificial intelligence (AI)", "人工智能<br>AI / ML / DL 三者关系")
a("machine learning", "机器学习<br>learn from data 从数据中学习")
a("deep learning", "深度学习<br>multi-layer neural network 多层神经网络")
a("model / training / inference", "模型 / 训练 / 推理<br>inference on new data 推理新数据")
a("feature / label / sample", "特征 / 标签 / 样本<br>labeled data 有标签数据")
a("training / validation / test set", "训练 / 验证 / 测试集<br>avoid data leakage 避免数据泄漏")
a("supervised / unsupervised learning", "有监督 / 无监督学习<br>self-supervised 自监督")
a("reinforcement learning", "强化学习<br>agent / environment / reward 智能体/环境/奖励")
a("overfitting / underfitting", "过拟合 / 欠拟合<br>regularization 正则化缓解过拟合")
a("hyperparameter", "超参数<br>tune hyperparameters 调超参数")
a("loss function", "损失函数<br>minimize the loss 最小化损失")
a("gradient descent", "梯度下降<br>learning rate 学习率；converge 收敛")
a("backpropagation", "反向传播<br>propagate the error backward")
a("epoch / batch size", "轮次 / 批大小<br>mini-batch 小批量")
a("cross-validation", "交叉验证<br>train / test split 训练测试划分")
a("precision / recall / F1", "准确率 / 召回率 / F1<br>trade-off between precision and recall")
a("accuracy / confusion matrix", "准确率 / 混淆矩阵<br>false positive / false negative")
a("bias-variance tradeoff", "偏差-方差权衡<br>reduce bias and variance")
a("embedding", "嵌入 / 向量表示<br>word embedding / word2vec")
a("fine-tune", "微调<br>fine-tune a pre-trained model 微调预训练模型")
a("inference engine / serving", "推理引擎 / 部署服务<br>low-latency inference")
a("transformer / attention", "变换器 / 注意力<br>self-attention 自注意力")
a("token / tokenizer", "词元 / 分词器<br>subword tokenization 子词切分")
a("prompt / RLHF", "提示 / 人类反馈强化学习<br>prompt engineering 提示工程")
a("ablation study", "消融实验<br>An ablation study verifies each module.")
a("state-of-the-art (SOTA)", "当前最优<br>a state-of-the-art model")

# ============================================================
# G09 代码报错与日志 (Error Messages & Logs)
# ============================================================
a = g("G09 代码报错与日志")
a("error / warning / fatal error", "错误 / 警告 / 致命错误<br>syntax error 语法错误")
a("undefined reference / linker error", "未定义引用 / 链接错误<br>漏链接库；函数声明与定义不一致")
a("segmentation fault (core dumped)", "段错误<br>空指针、越界访问、数组越界")
a("out of memory", "内存不足<br>分配过大；内存泄漏累积")
a("stack overflow", "栈溢出<br>递归过深无终止条件")
a("infinite loop", "死循环<br>循环条件恒真；忘记更新计数器")
a("null pointer exception", "空指针异常<br>对象未初始化；解引用空引用")
a("permission denied", "权限不足<br>文件权限；端口被占用")
a("command not found", "命令未找到<br>环境变量 PATH 未配置")
a("timeout", "超时<br>网络不通；请求时间过长")
a("deprecated", "已废弃（警告）<br>API 已不推荐使用，但尚可用")
a("unreachable code", "不可达代码<br>return 之后的语句")
a("race condition / data race", "数据竞争<br>多线程未加锁")
a("memory leak detected", "检测到内存泄漏<br>malloc / new 未对应 free / delete")
a("compile error vs. runtime error", "编译错误 vs. 运行时错误<br>compile-time 编译期；run-time 运行期")
a("exception / throw / catch", "异常 / 抛出 / 捕获<br>uncaught exception 未捕获异常")
a("assertion failed", "断言失败<br>assert(x > 0) 条件不成立")
a("buffer overflow", "缓冲区溢出<br>stack-based buffer overflow 栈溢出攻击")

# ============================================================
# G10 高频固定搭配与动词 (Collocations & Verbs)
# ============================================================
a = g("G10 高频固定搭配与动词")
a("allocate / free memory", "分配 / 释放内存<br>malloc / free in C")
a("traverse a tree", "遍历一棵树<br>traverse in pre-order 前序遍历")
a("compile source code", "编译源代码<br>compile 源文件 → 目标代码")
a("resolve a name", "解析名称<br>resolve a DNS name")
a("invoke a method", "调用方法<br>invoke method() 调用")
a("dispatch a process", "分派进程<br>dispatch to CPU 派发到处理器")
a("emit code", "生成代码<br>emit machine code 生成机器码")
a("cache a result", "缓存结果<br>cache the result for reuse")
a("parse input", "解析输入<br>parse a grammar 解析语法")
a("inherit from / override", "继承自 / 重写<br>inherit from a base class")
a("bottleneck", "瓶颈<br>a performance bottleneck 性能瓶颈")
a("trade-off", "取舍<br>There is a trade-off between speed and memory.")
a("worst case", "最坏情况<br>in the worst case 在最坏情况下")
a("in-place", "原地<br>sort in-place 原地排序")
a("by reference", "按引用<br>pass by reference 按引用传参")
a("access violation", "访问违规<br>memory access violation")
a("network throughput", "网络吞吐量<br>high throughput 高吞吐量")
a("latency vs. bandwidth", "时延 vs. 带宽<br>high bandwidth, high latency")
a("optimal solution", "最优解<br>find the optimal solution")
a("arbitrary", "任意的<br>an arbitrary input 任意输入")
a("deterministic", "确定性的<br>a deterministic algorithm")
a("redundant", "冗余的<br>redundant data 冗余数据")
a("contiguous", "连续的<br>contiguous memory 连续内存")
a("concurrent", "并发的<br>concurrent execution")
a("recursive", "递归的<br>a recursive definition")
a("converge", "收敛<br>gradient descent converges")
a("emit / omit", "生成 / 省略<br>emit machine code；omit the parameter")
a("propose / evaluate / outperform", "提出 / 评估 / 优于<br>We propose a novel framework... / outperforms SOTA")
a("ablation study", "消融实验<br>verify contribution of each module")
a("generalize well", "泛化好<br>the model generalizes well to unseen data")
a("the time complexity of", "…的时间复杂度<br>The time complexity of quicksort is O(n log n).")
a("in the wild", "在真实环境中<br>tested in the wild")
a("end-to-end", "端到端<br>an end-to-end solution")
a("real-world scenario", "真实场景<br>in a real-world scenario")
a("minimize / maximize", "最小化 / 最大化<br>minimize the loss function")

print(f"total cards: {len(CARDS)}")
from collections import Counter
groups = Counter(c[2] for c in CARDS)
for g in sorted(groups):
    print(f"  {g}: {groups[g]}")

# ============================================================
# 数据文件 + MP3 + IPA
# ============================================================
import re

def sanitize(en):
    s = en.lower().strip().replace('"', ' ').replace('...', ' ')
    s = re.sub(r"[^a-z0-9]+", "_", s)
    s = re.sub(r"_+", "_", s).strip("_")
    return (s[:60] or "item")

AUDIO_DIR = BASE / "audio"
INDEX_FILE = AUDIO_DIR / "audio_index.json"
idx = json.loads(INDEX_FILE.read_text(encoding="utf-8")) if INDEX_FILE.exists() else {}

data = []
for en, zh, group in CARDS:
    path = f"audio/{sanitize(en)}.mp3"
    audio = path if (BASE / path).exists() else ""
    if audio: idx[en] = audio
    data.append({"en": en, "zh": zh, "group": group, "ipa": "", "audio": audio})

# IPA
IPA_CACHE = json.loads((BASE / "phonetics.json").read_text(encoding="utf-8")) if (BASE / "phonetics.json").exists() else {}
LETTER_IPA = {
    'a': 'eɪ', 'b': 'biː', 'c': 'siː', 'd': 'diː', 'e': 'iː', 'f': 'ef',
    'g': 'dʒiː', 'h': 'eɪtʃ', 'i': 'aɪ', 'j': 'dʒeɪ', 'k': 'keɪ', 'l': 'el',
    'm': 'em', 'n': 'en', 'o': 'oʊ', 'p': 'piː', 'q': 'kjuː', 'r': 'ɑːr',
    's': 'es', 't': 'tiː', 'u': 'juː', 'v': 'viː', 'w': 'ˈdʌbəljuː',
    'x': 'eks', 'y': 'waɪ', 'z': 'ziː',
}

def token_letters(tok):
    if re.fullmatch(r"[A-Za-z]{2,}", tok) and tok.isupper():
        return '/' + ' '.join(LETTER_IPA[c.lower()] for c in tok) + '/'
    return None

for d in data:
    toks = re.findall(r"[A-Za-z0-9.]+", d["en"].replace('...', ' '))
    parts = []
    for tok in toks:
        key = 'w:' + tok.lower()
        ipa = IPA_CACHE.get(key) or token_letters(tok)
        if ipa: parts.append(ipa)
    d["ipa"] = ' '.join(parts)

# 写 data.json
(OUT_DIR / "cs_data.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"data written: {len(data)} cards")

# ============================================================
# 生成 MP3
# ============================================================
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
    # 重新 attach
    for d in data:
        p = f"audio/{sanitize(d['en'])}.mp3"
        if (BASE / p).exists(): d["audio"] = p
    (OUT_DIR / "cs_data.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")

INDEX_FILE.write_text(json.dumps(idx, ensure_ascii=False, indent=0), encoding="utf-8")

# ============================================================
# 构建网页
# ============================================================
TEMPLATE = (BASE / "template.html").read_text(encoding="utf-8")
with open(OUT_DIR / "cs_data.json", "r", encoding="utf-8") as f:
    data_for_page = json.load(f)
DATA_JSON = json.dumps(data_for_page, ensure_ascii=False)

page = (TEMPLATE
    .replace('const DATA = JSON.parse(document.getElementById(\'data\').textContent);',
             'const DATA = ' + DATA_JSON + ';')
    .replace("const KNOWN_KEY = 'vc_known';", "const KNOWN_KEY = 'cs_known';")
    .replace("const WRONG_KEY = 'vc_wrong';", "const WRONG_KEY = 'cs_wrong';")
    .replace("<title>英语词汇卡 | Vocabulary Cards</title>",
             "<title>计算机英语术语背诵手册</title>")
    .replace("<h1>英语词汇卡 <small>点击卡片 · 看英文想中文</small></h1>",
             "<h1>计算机英语 <small>点击卡片 · 看英文想中文</small></h1>")
    .replace("<footer>答错自动收录错题本 · 在错题本答对后消除 · 数据保存在本地浏览器</footer>",
             "<footer>计算机自学 · 英语术语手册 · 答错自动收录错题本 · 10 大模块覆盖 408 统考/面试/论文</footer>")
)

(OUT_DIR / "index.html").write_text(page, encoding="utf-8")
print("index.html written")

# ============================================================
# 复制 audio/ 到 cs_cards/
# ============================================================
AUDIO_OUT = OUT_DIR / "audio"
if AUDIO_OUT.exists(): shutil.rmtree(AUDIO_OUT)
shutil.copytree(AUDIO_DIR, AUDIO_OUT)
print("audio/ copied")

# ============================================================
# Anki apkg
# ============================================================
try:
    import genanki
    MODEL = genanki.Model(
        1846213054,
        "计算机英语（英文→中文）",
        fields=[{"name": "英文"}, {"name": "中文"}, {"name": "分组"}],
        templates=[{
            "name": "Card 1",
            "qfmt": '<div style="font-size:26px;font-weight:700;white-space:pre-wrap;">{{英文}}</div>',
            "afmt": '{{FrontSide}}<hr id="answer"><div style="font-size:22px;color:#4f6ef7;font-weight:600;white-space:pre-wrap;">{{中文}}</div>',
        }],
    )
    deck = genanki.Deck(2059400118, "计算机自学 · 英语术语手册")
    IPA_STYLE = ' style="font-size:14px;color:#6b7280;font-weight:400;margin-top:6px"'
    for d in data_for_page:
        en_field = d["en"] + (f"<div{IPA_STYLE}>{d['ipa']}</div>" if d.get("ipa") else "")
        deck.add_note(genanki.Note(
            model=MODEL,
            fields=[en_field, d["zh"], d["group"]],
            tags=[d["group"].split()[0]],
            guid=genanki.guid_for("cs::" + d["en"]),
        ))
    genanki.Package(deck).write_to_file(str(OUT_DIR / "计算机英语术语.apkg"))
    print("apkg written")
except ImportError:
    print("genanki not installed, skipping apkg")

print("DONE")
