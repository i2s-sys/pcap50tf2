nsl-kdd normal是0 abnormal是1
特征数量为41
数据路径：test_data.csv

NSL-KDD介绍:
NSL-KDD 是一个为解决 [1] 中提到的 KDD'99 数据集的一些固有问题而提出的数据集。尽管这个新版本的 KDD 数据集
然存在 McHugh [2] 讨论的一些问题，并且可能不是现有真实网络的完美代表，但由于缺乏基于网络的 IDS 的公共数据集，
我们相信它仍然可以作为有效的基准数据集，帮助研究人员比较不同的入侵检测方法。此外，NSL-KDD 训练和测试集中的记录数是合理的。
这一优势使得在完整集合上运行实验变得经济实惠，而无需随机选择一小部分。因此，不同研究工作的评估结果将是一致且可比较的。

bit_widths = [32, 3, 70, 11, 32, 32, 1, 32, 32, 32, 32, 1, 32, 32, 32, 32, 32, 32, 32, 32, 1, 1, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32]

bit_widths = [
    32,  # duration (Real)
    3,   # protocol_type (Nominal, 3 categories)
    70,  # service (Nominal, 70 categories)
    11,  # flag (Nominal, 11 categories)
    32,  # src_bytes (Real)
    32,  # dst_bytes (Real)
    1,   # land (Binary)
    32,  # wrong_fragment (Real)
    32,  # urgent (Real)
    32,  # hot (Real)
    32,  # num_failed_logins (Real)
    1,   # logged_in (Binary)
    32,  # num_compromised (Real)
    32,  # root_shell (Real)
    32,  # su_attempted (Real)
    32,  # num_root (Real)
    32,  # num_file_creations (Real)
    32,  # num_shells (Real)
    32,  # num_access_files (Real)
    32,  # num_outbound_cmds (Real)
    1,   # is_host_login (Binary)
    1,   # is_guest_login (Binary)
    32,  # count (Real)
    32,  # srv_count (Real)
    32,  # serror_rate (Real)
    32,  # srv_serror_rate (Real)
    32,  # rerror_rate (Real)
    32,  # srv_rerror_rate (Real)
    32,  # same_srv_rate (Real)
    32,  # diff_srv_rate (Real)
    32,  # srv_diff_host_rate (Real)
    32,  # dst_host_count (Real)
    32,  # dst_host_srv_count (Real)
    32,  # dst_host_same_srv_rate (Real)
    32,  # dst_host_diff_srv_rate (Real)
    32,  # dst_host_same_src_port_rate (Real)
    32,  # dst_host_srv_diff_host_rate (Real)
    32,  # dst_host_serror_rate (Real)
    32,  # dst_host_srv_serror_rate (Real)
    32,  # dst_host_rerror_rate (Real)
    32,  # dst_host_srv_rerror_rate (Real)
]

