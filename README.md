# AI数字员工协同教学系统

一个基于 Streamlit 的电商销售数据分析与AI报告生成系统，用于教学场景。

## 功能特性

- 📊 **Excel数据上传** - 支持上传电商销售数据Excel文件
- 📈 **自动数据分析** - 自动计算销售额、销量、客单价等关键指标
- 📉 **可视化图表** - 生成商品销售额TOP5、地区销售额对比、每日销售额趋势图表
- 💬 **学生回答问题** - 引导学生进行数据分析思考
- 🤖 **AI报告生成** - 调用Coze API生成智能分析报告

## 项目结构

```
AI数字员工协同教学系统/
├── app.py                    # Streamlit主应用
├── analysis.py               # 数据分析模块
├── coze_api.py               # Coze API调用模块
├── requirements.txt          # Python依赖包
├── .env.example             # 环境变量示例
├── .streamlit/
│   └── config.toml          # Streamlit配置
├── output/                  # 图表输出目录
└── 电商销售数据_样例.xlsx  # 示例数据文件
```

## 安装步骤

### 1. 克隆或下载项目

```bash
cd AI数字员工协同教学系统
```

### 2. 创建虚拟环境（推荐）

```bash
python -m venv venv
```

激活虚拟环境：

**Windows:**
```bash
venv\Scripts\activate
```

**Linux/Mac:**
```bash
source venv/bin/activate
```

### 3. 安装依赖

```bash
pip install -r requirements.txt
```

### 4. 配置环境变量

复制 `.env.example` 为 `.env`：

```bash
copy .env.example .env
```

编辑 `.env` 文件，填入你的 Coze API 配置：

```env
COZE_RUN_URL=https://your-coze-workflow-url
COZE_PROJECT_TOKEN=your-project-token
```

## 使用方法

### 启动应用

```bash
streamlit run app.py
```

### 使用流程

1. **步骤一：上传学习文件** - 上传电商销售数据Excel文件
2. **步骤二：获取数据分析结果** - 查看系统自动生成的数据分析和图表
3. **步骤三：回答问题** - 填写三个思考问题
4. **步骤四：生成电商数据分析报告** - 点击提交，AI生成完整分析报告

### Excel数据格式要求

Excel文件需包含以下字段：

- `日期` - 销售日期
- `商品名称` - 商品名称
- `商品类别` - 商品分类
- `地区` - 销售地区
- `销量` - 销售数量
- `销售额` - 销售金额
- `客单价` - 每单平均金额

## 技术栈

- **前端框架**: Streamlit
- **数据分析**: Pandas, Matplotlib
- **AI集成**: Coze API
- **环境管理**: python-dotenv

## 开发说明

### 核心模块说明

- **app.py** - 主应用入口，包含页面布局和交互逻辑
- **analysis.py** - 数据分析函数，处理Excel数据并生成图表
- **coze_api.py** - Coze API调用封装，处理AI报告生成

### 自定义样式

页面样式在 `app.py` 的 `<style>` 标签中定义，使用莫兰迪配色方案。

## 常见问题

### 字体显示问题

如果图表中文字显示异常，请确保系统安装了中文字体（SimHei 或 Microsoft YaHei）。

### API调用失败

检查 `.env` 文件中的配置是否正确，确保 Coze API 密钥有效。

## 许可证

本项目仅供教学使用。
