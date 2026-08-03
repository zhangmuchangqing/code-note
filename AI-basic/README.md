 <!-- 电影信息爬虫 -->

基于 Python 的 TMDB（The Movie Database）电影信息爬虫，支持爬取排行榜、正在上映、即将上映、热门等任意列表页的电影详细信息，输出为 CSV 文件。

---

## 环境要求

- Python 3.7+
- 依赖库：`requests`、`lxml`

```bash
pip install requests lxml
```

---

## 快速开始

```bash
python 1.py
```

运行后自动爬取 TMDB 高分电影排行榜（Top Rated），结果保存为 `top_rated_movies.csv`。

---

## 输出字段

| 字段 | 说明 | 示例 |
|------|------|------|
| 电影名称 | 电影中文/英文名 | 肖申克的救赎 |
| 年份 | 上映年份 | 1994 |
| 上映时间 | 完整上映日期 | 1994-09-23 |
| 类型 | 电影类型 | 剧情, 犯罪 |
| 评分 | 用户评分 | 8.7 |
| 时长 | 影片时长 | 2小时22分钟 |
| 导演 | 导演姓名 | 弗兰克·德拉邦特 |
| 作者 | 编剧姓名 | 斯蒂芬·金 |
| 主演 | 前5位主演 | 蒂姆·罗宾斯, 摩根·弗里曼 |
| 简介 | 电影简介 | 一场谋杀案使得银行家安迪蒙冤入狱... |

---

## 项目架构

爬虫由三个独立模块组成，各司其职：

```
┌─────────────────────────────────────────────────┐
│  get_movie_links_from_page(url)                 │
│  从列表页提取所有电影详情页链接                    │
│  输入: 列表页 URL                                │
│  输出: 电影详情页 URL 列表                        │
└────────────────────┬────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────┐
│  parse_movie_detail(url)                        │
│  解析单个电影详情页，提取所有字段                  │
│  输入: 电影详情页 URL                             │
│  输出: 电影信息字典                               │
│  ★ 此函数是通用的，任何 TMDB 电影详情页都能解析    │
└────────────────────┬────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────┐
│  save_to_csv(movie_list, filename)              │
│  将电影数据写入 CSV 文件                          │
│  输入: 电影字典列表 + 文件名                      │
│  输出: CSV 文件                                  │
└─────────────────────────────────────────────────┘
```

### 核心要点

- **`parse_movie_detail` 是通用的**：只要传入合法的 TMDB 电影详情页 URL，它都能正确解析。优先从 JSON-LD 结构化数据提取，缺失时回退到 HTML 元素提取。
- **要爬其他页面，只需修改传给 `get_movie_links_from_page` 的 URL**，不需要改解析逻辑。

---

## 爬取其他页面

### 修改目标 URL

在 `1.py` 的 `main()` 中，修改传入的 URL 即可：

```python
# 高分电影（默认）
movie_urls = get_movie_links_from_page("https://www.themoviedb.org/movie/top-rated")

# 正在上映
movie_urls = get_movie_links_from_page("https://www.themoviedb.org/movie/now-playing")

# 即将上映
movie_urls = get_movie_links_from_page("https://www.themoviedb.org/movie/upcoming")

# 热门电影
movie_urls = get_movie_links_from_page("https://www.themoviedb.org/movie/popular")
```

### 翻页爬取

TMDB 列表页通过 `?page=N` 翻页，在 `main()` 中添加循环即可：

```python
for page in range(1, 6):  # 爬取前 5 页
    url = f"https://www.themoviedb.org/movie/top-rated?page={page}"
    movie_urls = get_movie_links_from_page(url)
    # ... 解析和保存
```

### 爬取多个分类

```python
categories = {
    "top_rated":   "https://www.themoviedb.org/movie/top-rated",
    "now_playing": "https://www.themoviedb.org/movie/now-playing",
    "upcoming":    "https://www.themoviedb.org/movie/upcoming",
    "popular":     "https://www.themoviedb.org/movie/popular",
}

for name, url in categories.items():
    movie_urls = get_movie_links_from_page(url)
    # ... 解析后保存到 f"{name}_movies.csv"
```

---

## 解析策略说明

`parse_movie_detail` 采用双层解析策略，确保最大兼容性：

### 第一层：JSON-LD 结构化数据（优先）

从 `<script type="application/ld+json">` 中提取，数据最完整、最准确，包括：
- 电影名称、简介、上映日期
- 类型、评分、时长
- 导演、编剧、演员

### 第二层：HTML 元素回退（备用）

当 JSON-LD 中缺少某些字段时，从 HTML 中补充：
- 标题：`<title>` 标签 → `<meta og:title>`
- 评分：`user_score_chart` 的 `data-percent` 属性
- 时长：`runtime` 元素
- 类型：`genres` 元素
- 简介：`overview` 元素
- 导演：`itemprop="director"` 元素
- 演员：`cast` 列表元素

---

## 链接过滤机制

从列表页提取链接时，会通过 `is_valid_movie_detail()` 进行格式校验，只保留真正的电影详情页链接：

```
/movie/278-the-shawshank-redemption  ✔ 有效（数字 ID + 名称）
/movie/upcoming                       ✗ 无效（分类导航页）
/movie/now-playing                    ✗ 无效（分类导航页）
/movie/top-rated                      ✗ 无效（分类导航页）
```

这样可以避免将分类导航页误当作电影详情页来解析，防止 CSV 中出现 "Invalid Permissions"、"即将上映电影" 等无意义数据。

---

## 反爬策略

- 每次请求间隔 1 秒（可在代码中调整 `time.sleep` 的值）
- 使用浏览器 User-Agent 模拟正常访问
- 建议不要设置过短的间隔，避免 IP 被限制

---

## 常见问题

### Q: CSV 中出现了 "Invalid Permissions" 等异常数据？

这通常是因为链接过滤不严格，把 TMDB 的分类导航页（如 `/movie/upcoming`）当成了电影详情页。确认 `get_movie_links_from_page` 中的 `is_valid_movie_detail` 函数已正确应用。

### Q: 爬取结果为空？

检查以下几点：
1. 网络是否能正常访问 TMDB
2. TMDB 页面结构是否发生变化（可在浏览器中打开目标页面确认）
3. 目标页面是否确实包含电影列表

### Q: 如何修改保存的文件名？

修改 `save_to_csv` 调用中的 `filename` 参数即可，例如：

```python
save_to_csv(all_movies, "now_playing_movies.csv")
```

---

## 项目文件

| 文件 | 说明 |
|------|------|
| `1.py` | 爬虫主程序（简洁版） |
| `爬虫使用说明.py` | 带详细注释的扩展版，支持翻页、多分类等高级功能 |
| `top_rated_movies.csv` | 爬取结果输出文件 |