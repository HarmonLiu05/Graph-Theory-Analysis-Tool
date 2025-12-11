# 📊 Graph Theory Analysis Tool / 图论分析工具

![Python Version](https://img.shields.io/badge/python-3.8%2B-blue?style=flat-square&logo=python)
![License](https://img.shields.io/badge/license-MIT-green?style=flat-square)
![NetworkX](https://img.shields.io/badge/Library-NetworkX-orange?style=flat-square)
![Matplotlib](https://img.shields.io/badge/Library-Matplotlib-yellow?style=flat-square)

[English](#-english-description) | [简体中文](#-项目介绍)

---

## 📖 Introduction / 简介

This project is a Python-based tool designed for **Discrete Mathematics** and **Graph Theory** experiments. It reads an **Incidence Matrix** from a text file and performs comprehensive analysis on the corresponding undirected graph.

本项目是一个基于 Python 的图论分析工具，专为**离散数学**实验设计。它可以从文本文件中读取无向图的**关联矩阵**，并执行可视化的构建、属性分析及连通性判断。

---

## ✨ Features / 功能特性

The program executes the following 5 core tasks:
程序包含以下 5 项核心功能：

1.  **📈 Visualization (图的可视化)**
    *   Uses `NetworkX` and `Matplotlib` to render the graph.
    *   **Smart Labeling**: Edge labels are positioned above the lines to avoid overlapping.
    *   Supports visualization of **self-loops** and **parallel edges**.
    *   使用圆形布局绘制，标签显示在连线上方，完美支持自环和重边的显示。

2.  **🔢 Degree & Neighborhood (度数与邻域)**
    *   Calculates the degree of each vertex.
    *   Lists the neighborhood set (connected vertices) for each node.
    *   计算每个顶点的度数，并列出其邻域集合。

3.  **🔍 Simple Graph Check (简单图判断)**
    *   Analyzes the matrix to detect self-loops and parallel edges.
    *   Deterministically checks if the graph classifies as a "Simple Graph".
    *   通过检测矩阵列向量判断是否存在自环和重边，从而判定是否为简单图。

4.  **🧮 Adjacency Matrix Conversion (相邻矩阵转换)**
    *   Converts the input Incidence Matrix into an Adjacency Matrix ($A_{ij}$ represents edge counts).
    *   将关联矩阵转换为相邻矩阵输出。

5.  **🌐 Connectivity Analysis (连通性分析)**
    *   Implements **BFS (Breadth-First Search)** to determine graph connectivity.
    *   Outputs the number of connected components and lists vertices in each branch.
    *   基于广度优先搜索 (BFS) 算法，输出连通分支数量及每个分支的具体顶点。

---

## 🛠️ Installation / 安装说明

1.  **Clone the repository / 克隆项目**
    ```bash
    git clone https://github.com/YourUsername/Graph-Analysis-Tool.git
    cd Graph-Analysis-Tool
    ```

2.  **Install Dependencies / 安装依赖**
    Make sure you have Python installed. Then run:
    确保已安装 Python，然后运行：
    ```bash
    pip install numpy networkx matplotlib
    ```

---

## 📄 Input Data Format / 数据格式

The program reads from a `.txt` file (default: `data.txt`). The format rules are strict:
程序默认读取 `data.txt`。格式要求如下：

*   **Line 1**: `n m` (Vertices count, Edges count) / (顶点数 边数)
*   **Next Lines**: The Incidence Matrix ($n \times m$) / 关联矩阵内容

### Example (`data.txt`)
A graph with 4 vertices and 5 edges:
一个 4 个顶点、5 条边的示例：

```text
4 5
1 1 0 0 0
1 0 1 1 0
0 1 1 0 1
0 0 0 1 1