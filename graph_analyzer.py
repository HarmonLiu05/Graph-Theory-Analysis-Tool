import numpy as np
import networkx as nx
import matplotlib.pyplot as plt

class GraphAnalysis:
    def __init__(self, incidence_matrix):
        """
        初始化
        :param incidence_matrix: 关联矩阵 (numpy array)
        """
        self.B = np.array(incidence_matrix, dtype=int)
        self.num_vertices, self.num_edges = self.B.shape
        self.vertices = [f"v{i+1}" for i in range(self.num_vertices)]
        self.edges = [f"e{j+1}" for j in range(self.num_edges)]
        
        # 解析关联矩阵为边列表
        self.edge_list_indices = []
        for j in range(self.num_edges):
            col = self.B[:, j]
            indices = np.where(col != 0)[0]
            
            if len(indices) == 2:
                # 普通边
                u, v = indices[0], indices[1]
                self.edge_list_indices.append((u, v, j))
            elif len(indices) == 1:
                # 自环
                u = indices[0]
                self.edge_list_indices.append((u, u, j))
            else:
                pass

    def task1_visualize(self):
        """
        1. 图的可视化 (优化版：标签位于连线上方，不覆盖线)
        """
        print("-" * 30)
        print("任务1: 图的可视化...")
        
        G = nx.MultiGraph()
        G.add_nodes_from(self.vertices)
        
        edge_labels = {}
        for u, v, edge_idx in self.edge_list_indices:
            u_name = self.vertices[u]
            v_name = self.vertices[v]
            e_name = self.edges[edge_idx]
            G.add_edge(u_name, v_name)
            edge_labels[(u_name, v_name)] = e_name

        plt.figure(figsize=(10, 8))
        
        # 使用圆形布局 (对于有重边和自环的图，圆形布局通常显示最清晰)
        pos = nx.circular_layout(G)
        # 如果你喜欢之前的布局，可以用下面这行：
        # pos = nx.spring_layout(G, seed=42, k=0.8)

        # 1. 绘制节点
        nx.draw_networkx_nodes(G, pos, node_size=800, node_color='skyblue', edgecolors='black')
        nx.draw_networkx_labels(G, pos, font_size=12)
        
        # 2. 绘制边 (画弯曲的边，这样重边能分开)
        # connectionstyle='arc3, rad=0.1' 让边稍微弯曲，避免重边完全重合
        ax = plt.gca()
        for e in G.edges(data=True):
            # 获取边的起点和终点坐标
            u, v = e[0], e[1]
            
            # 这里使用内置的绘制只是为了简单，
            # 实际上 networkx 对于多重边的绘制支持一般，
            # 为了作业简单，我们还是用标准的 draw_networkx_edges
            pass
            
        # 这里的 connectionstyle 主要是为了让自环和重边稍微好看一点
        # 只要你用的是 MultiGraph，NetworkX 会尝试处理，但效果有限。
        # 对于作业来说，标准的直线绘制即可，重点是标签。
        nx.draw_networkx_edges(G, pos, width=2, edge_color='gray')

        # 3. 绘制标签 (核心修改！)
        nx.draw_networkx_edge_labels(
            G, pos, 
            edge_labels=edge_labels, 
            font_color='red',
            font_size=10,
            font_weight='bold',
            # === 关键修改如下 ===
            # 'bottom' 表示文字的底部对齐边线，所以文字会跑道线上面去
            verticalalignment='bottom', 
            # 保持旋转，让文字顺着线走
            rotate=True,
            label_pos=0.43,
            # 使用透明边框，利用 pad=2 把文字再往上顶一点点像素
            bbox=dict(facecolor='none', edgecolor='none', alpha=0, pad=2) 
        )
        
        plt.title("Graph Visualization (Labels Above Edges)")
        plt.axis('off')
        plt.show()
    def task2_degree_and_neighbors(self):
        """
        2. 输出每个点的度数，每个点的邻域
        """
        print("-" * 30)
        print("任务2: 顶点度数与邻域")
        
        degrees = np.zeros(self.num_vertices, dtype=int)
        neighbors = {i: set() for i in range(self.num_vertices)}
        
        for u, v, _ in self.edge_list_indices:
            if u == v: # 自环
                degrees[u] += 2
                neighbors[u].add(self.vertices[u])
            else:
                degrees[u] += 1
                degrees[v] += 1
                neighbors[u].add(self.vertices[v])
                neighbors[v].add(self.vertices[u])
        
        for i in range(self.num_vertices):
            v_name = self.vertices[i]
            neigh_list = sorted(list(neighbors[i]))
            print(f"  {v_name}: 度数 = {degrees[i]}, 邻域 = {neigh_list}")

    def task3_is_simple_graph(self):
        """
        3. 判断该图是否为简单图
        """
        print("-" * 30)
        print("任务3: 判断简单图")
        
        has_self_loop = False
        has_parallel_edges = False
        
        # 检查自环
        for u, v, _ in self.edge_list_indices:
            if u == v:
                has_self_loop = True
                break
        
        # 检查多重边
        existing_pairs = set()
        for u, v, _ in self.edge_list_indices:
            pair = tuple(sorted((u, v)))
            if pair in existing_pairs:
                has_parallel_edges = True
                break
            existing_pairs.add(pair)
            
        is_simple = not has_self_loop and not has_parallel_edges
        
        print(f"  存在自环: {has_self_loop}")
        print(f"  存在多重边: {has_parallel_edges}")
        print(f"  >> 结论: 该图{'是' if is_simple else '不是'}简单图")

    def task4_adjacency_matrix(self):
        """
        4. 输出相邻矩阵 A
        """
        print("-" * 30)
        print("任务4: 相邻矩阵 A")
        
        self.A = np.zeros((self.num_vertices, self.num_vertices), dtype=int)
        
        for u, v, _ in self.edge_list_indices:
            if u == v:
                self.A[u][v] += 1
            else:
                self.A[u][v] += 1
                self.A[v][u] += 1
        
        print(self.A)

    def task5_connectivity(self):
        """
        5. 连通性分析
        """
        print("-" * 30)
        print("任务5: 连通性分析")
        
        visited = [False] * self.num_vertices
        components = []
        
        for i in range(self.num_vertices):
            if not visited[i]:
                component_nodes = []
                queue = [i]
                visited[i] = True
                
                while queue:
                    curr = queue.pop(0)
                    component_nodes.append(self.vertices[curr])
                    
                    for neighbor in range(self.num_vertices):
                        if self.A[curr][neighbor] > 0 and not visited[neighbor]:
                            visited[neighbor] = True
                            queue.append(neighbor)
                
                components.append(component_nodes)
        
        print(f"  图是否连通: {'是' if len(components) == 1 else '否'}")
        print(f"  连通分支数: {len(components)}")
        for idx, comp in enumerate(components):
            print(f"  分支 {idx+1}: {comp}")

# ================= 文件读取函数 =================

def load_matrix_with_header(file_path):
    """
    读取带头信息的关联矩阵文件
    格式:
    n m (第一行)
    row1 ...
    row2 ...
    """
    matrix = []
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()
            
            # 1. 过滤掉空行
            valid_lines = [line.strip() for line in lines if line.strip()]
            
            if not valid_lines:
                print("错误：文件为空")
                return None

            # 2. 读取第一行 (n, m)，虽然 Python 读取后续行不需要显式用到 n 和 m，但可以用来校验
            header = valid_lines[0].split()
            n_rows = int(header[0])
            m_cols = int(header[1])
            print(f"读取到文件头: 顶点数={n_rows}, 边数={m_cols}")
            
            # 3. 读取后续的矩阵数据
            for line in valid_lines[1:]:
                # 处理空格或制表符分隔
                row_str = line.split()
                row = [int(x) for x in row_str]
                matrix.append(row)
                
            # 简单校验
            if len(matrix) != n_rows:
                print(f"警告：头文件声明有 {n_rows} 行，但实际读取了 {len(matrix)} 行。")
            
            return matrix

    except FileNotFoundError:
        print(f"错误：找不到文件 '{file_path}'")
        return None
    except Exception as e:
        print(f"读取错误: {e}")
        return None

# ================= 主程序 =================

if __name__ == "__main__":
    # 默认文件名
    default_file = "data.txt"
    
    print(f"请输入文件名 (直接回车默认读取 '{default_file}'):")
    file_path = input(">> ").strip()
    
    if not file_path:
        file_path = default_file
        
    matrix_data = load_matrix_with_header(file_path)
    
    if matrix_data:
        print("\n关联矩阵读取成功:")
        for row in matrix_data:
            print(row)
            
        tool = GraphAnalysis(matrix_data)
        
        tool.task1_visualize()
        tool.task2_degree_and_neighbors()
        tool.task4_adjacency_matrix() # 提前算好邻接矩阵
        tool.task3_is_simple_graph()
        tool.task5_connectivity()