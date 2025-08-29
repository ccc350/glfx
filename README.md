# 关联分析案例
## 📌 项目简介
本项目实现了对两个信号的相关性分析，主要通过 **Pearson相关系数** 和 **互相关分析** 两种方法，分析两个通道信号的相似度和时延关系。  
常用于以下应用：
-信号处理与分析
-多通道传感器信号的相关性分析;
-时序数据的延迟关系与相似性检测.  
功能：
- **Pearson相关系数**：用于衡量两个信号的线性相关程度。
-  **互相关分析**：通过计算信号之间的互相关函数，识别信号的最大相关性及其延迟。
 ## 二、运行方式
1. 环境依赖
在运行之前，请确保已安装以下 Python 库：
```
pip install numpy scipy matplotlib
```
2. 运行代码
运行 main.py 文件：
 ```
python main.py
```
3. 输出结果

控制台输出：
- **Pearson** 相关系数和 **p** 值，用于衡量信号之间的线性相关性。
- **互相关最大值**，指示信号之间的最大相关性时延。

  可视化结果：
- **原始信号**：展示两个通道信号（带噪声和相位差）。
- **互相关分析图**：展示信号之间的互相关函数，并标注最大相关性所在的时延。
## 三、核心流程说明
1. 信号模拟

  首先生成两个具有 相位差 的正弦信号，并加入一定的 高斯噪声：
  ```
t = np.linspace(0, 10, 1000)  # 时间轴
channel1 = np.sin(2 * np.pi * 1 * t) + 0.1 * np.random.randn(len(t))  # 通道1
channel2 = np.sin(2 * np.pi * 1 * t + np.pi/4) + 0.1 * np.random.randn(len(t))  # 通道2（有相位差）
```
2. Pearson 相关系数

  使用 scipy.stats.pearsonr 函数计算两个信号的 Pearson 相关系数，用于衡量信号的线性相关性：
  ```
pearson_corr, p_value = pearsonr(channel1, channel2)
```
5. 互相关分析

  使用 scipy.signal.correlate 计算信号之间的 互相关函数，并找到最大相关值的时延：
  ```
cross_corr = correlate(channel2 - np.mean(channel2), channel1 - np.mean(channel1), mode='full')
lags = np.arange(-len(channel1)+1, len(channel1))
lag_at_max = lags[np.argmax(cross_corr)]
```
7. 可视化

  通过 matplotlib 可视化结果：
```
plt.figure(figsize=(12, 5))

plt.subplot(1, 2, 1)
plt.plot(t, channel1, label='channel1')
plt.plot(t, channel2, label='channel2')
plt.xlabel("time (s)")
plt.ylabel("Signal Amplitude")
plt.title("Original Signal")
plt.legend()

plt.subplot(1, 2, 2)
plt.plot(lags, cross_corr)
plt.xlabel("Delay (Samples)")
plt.ylabel("Cross-Correlation Value")
plt.title("Cross-Correlation Analysis")
plt.axvline(lag_at_max, color='r', linestyle='--', label=f'Maximum Correlation Delay={lag_at_max}')
plt.legend()

plt.tight_layout()
plt.show()
```


  
    
