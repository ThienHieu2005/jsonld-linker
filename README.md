# JSON-LD Linker: Open Data Knowledge Graph

## 1. Giới thiệu

JSON-LD Linker là một hệ thống tích hợp dữ liệu nhằm liên kết các nhà nghiên cứu trong dữ liệu nghiên cứu cục bộ (Local University Research Data) với các thực thể tương ứng trên DBpedia.

Hệ thống sử dụng JSON-LD, Entity Matching và Semantic Linking để tạo các liên kết giữa dữ liệu local và dữ liệu mở trên Web, từ đó hình thành một Knowledge Graph.

---

## 2. Mục tiêu

* Liên kết dữ liệu nghiên cứu cục bộ với DBpedia.
* Tạo semantic links sử dụng URI của DBpedia.
* Đánh giá độ chính xác liên kết (Linkage Accuracy).
* Trực quan hóa kết quả dưới dạng Knowledge Graph.
* Mô phỏng môi trường dữ liệu phân tán với nhiều node nghiên cứu.

---

## 3. Kiến trúc hệ thống

```text
                 +-------------------+
                 |  DBpedia Dataset  |
                 +-------------------+
                           |
                           |
          +----------------------------------+
          |         Master Node              |
          |      (master.py)                 |
          +----------------------------------+
               /              |             \
              /               |              \
             /                |               \
     +-----------+    +-----------+    +-----------+
     |  Node A   |    |  Node B   |    |  Node C   |
     +-----------+    +-----------+    +-----------+
```

* Node A: Local Research Data
* Node B: Local Research Data
* Node C: Local Research Data
* Master Node: Thu thập dữ liệu và thực hiện linking
* DBpedia: Nguồn dữ liệu toàn cục

---

## 4. Cấu trúc thư mục

```text
jsonld-linker
│
├── data
│   ├── create_data.py
│   ├── create_dbpedia.py
│   ├── dbpedia_snippets.json
│   ├── node_a_research.json
│   ├── node_b_research.json
│   └── node_c_research.json
│
├── nodes
│   ├── node_a.py
│   ├── node_b.py
│   └── node_c.py
│
├── output
│   ├── node_a_links.json
│   ├── node_b_links.json
│   ├── node_c_links.json
│   └── knowledge_graph.html
│
├── link_algorithm.py
├── master.py
├── visualize.py
└── README.md
```

---

## 5. Thuật toán Linking

Mỗi local researcher được so khớp với các DBpedia records.

Điểm matching được tính theo:

| Thuộc tính    | Trọng số |
| ------------- | -------- |
| Name          | 45       |
| Affiliation   | 25       |
| Research Area | 30       |
| Tổng          | 100      |

Công thức:

```text
Matching Score =
Name Similarity × 45
+ Affiliation Similarity × 25
+ Research Area Similarity × 30
```

Độ tương đồng chuỗi được tính bằng:

```python
SequenceMatcher().ratio()
```

Ngưỡng liên kết:

```text
Threshold = 70 điểm
```

Nếu:

```text
Matching Score ≥ 70
```

thì record được xem là linked.

---

## 6. Công nghệ sử dụng

* Python 3
* Flask
* Requests
* JSON / JSON-LD
* DBpedia SPARQL Endpoint
* PyVis
* NetworkX

---

## 7. Cách chạy dự án

### Bước 1: Tạo dữ liệu DBpedia

```bash
python data/create_dbpedia.py
```

### Bước 2: Tạo dữ liệu Local Research

```bash
python data/create_data.py
```

### Bước 3: Khởi động các node

Terminal 1:

```bash
python nodes/node_a.py
```

Terminal 2:

```bash
python nodes/node_b.py
```

Terminal 3:

```bash
python nodes/node_c.py
```

### Bước 4: Chạy Master Node

```bash
python master.py
```

Kết quả linking sẽ được lưu tại:

```text
output/
```

### Bước 5: Tạo Knowledge Graph

```bash
python visualize.py
```

Kết quả:

```text
output/knowledge_graph.html
```

---

## 8. Mô phỏng Node Failure

Để mô phỏng lỗi trong hệ phân tán:

### Bước 1

Khởi động:

```text
Node A
Node C
```

Không khởi động:

```text
Node B
```

hoặc tắt Node B bằng:

```text
Ctrl + C
```

### Bước 2

Chạy:

```bash
python master.py
```

### Kết quả mong đợi

```text
Node A: online
Node B: offline
Node C: online
```

Master Node vẫn tiếp tục:

* Thu thập dữ liệu từ Node A
* Thu thập dữ liệu từ Node C
* Thực hiện linking
* Tạo báo cáo kết quả

Điều này thể hiện khả năng chịu lỗi cơ bản (Fault Tolerance) của hệ thống.

---

## 9. Đánh giá kết quả

Linkage Accuracy:

```text
Linkage Accuracy =
Số bản ghi linked
-----------------
Tổng số bản ghi local
```

Ví dụ:

```text
15 / 19 = 78.95%
```

---

## 10. Kết quả đầu ra

### JSON Linking Results

* node_a_links.json
* node_b_links.json
* node_c_links.json

### Knowledge Graph

```text
output/knowledge_graph.html
```

Knowledge Graph thể hiện các liên kết semantic giữa local researchers và các thực thể DBpedia thông qua quan hệ tương đương thực thể (sameAs).

---

## 11. Đề tài

Học phần: Cơ sở dữ liệu phân tán

Đề tài:

**JSON-LD Linker: Open Data Knowledge Graph**

Category 8: Web Data & XML/JSON (Data Integration)
