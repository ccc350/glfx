import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import correlate
from scipy.stats import pearsonr

# ===== 1. 模拟两个通道信号 =====
np.random.seed(42)  # 设置随机种子，确保结果可重复
t = np.linspace(0, 10, 1000)  # 时间轴，生成从0到10秒的1000个数据点
channel1 = np.sin(2 * np.pi * 1 * t) + 0.1 * np.random.randn(len(t))  # 通道1：正弦信号加上高斯噪声
channel2 = np.sin(2 * np.pi * 1 * t + np.pi/4) + 0.1 * np.random.randn(len(t))  # 通道2：正弦信号加上相位差和噪声

# ===== 2. 算法1: Pearson相关系数 =====
pearson_corr, p_value = pearsonr(channel1, channel2)  # 计算Pearson相关系数及p值
print(f"Pearson相关系数: {pearson_corr:.4f}, p值: {p_value:.4e}")  # 输出相关系数和p值

# ===== 3. 算法2: 互相关分析 =====
cross_corr = correlate(channel2 - np.mean(channel2), channel1 - np.mean(channel1), mode='full')  # 计算互相关函数，减去均值以去除直流分量
lags = np.arange(-len(channel1)+1, len(channel1))  # 定义延迟范围，从负的最大延迟到正的最大延迟
lag_at_max = lags[np.argmax(cross_corr)]  # 找到互相关函数最大值的延迟
print(f"互相关最大值出现在延迟 {lag_at_max} 个采样点")  # 输出最大相关性的时延

# ===== 4. 可视化 =====
plt.figure(figsize=(12, 5))  # 设置图形大小

# 子图1：展示原始信号
plt.subplot(1, 2, 1)
plt.plot(t, channel1, label='channel1')  # 绘制通道1的信号
plt.plot(t, channel2, label='channel2')  # 绘制通道2的信号
plt.xlabel("time (s)")
plt.ylabel("Signal Amplitude")
plt.title("Original Signal")
plt.legend()

# 子图2：展示互相关分析的结果
plt.subplot(1, 2, 2)
plt.plot(lags, cross_corr)  # 绘制互相关函数
plt.xlabel("Delay (Samples)")
plt.ylabel("Cross-Correlation Value")
plt.title("Cross-Correlation Analysis")
plt.axvline(lag_at_max, color='r', linestyle='--', label=f'Maximum Correlation Delay={lag_at_max}')  # 添加标记最大相关的延迟
plt.legend()

plt.tight_layout()
plt.show()
