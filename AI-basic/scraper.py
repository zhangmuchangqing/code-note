import requests
from lxml import html
import csv
import json
import re
import time
import random

TMDB_BASE_URL = "https://www.themoviedb.org/"

PAGE_URL = "https://www.themoviedb.org/movie/top-rated"

ENABLE_PAGINATION = False
START_PAGE = 1
MAX_PAGES = 5

OUTPUT_FILENAME = "top_rated_movies.csv"

MIN_SLEEP = 1.0
MAX_SLEEP = 2.0


def get_movie_links_from_page(page_url):
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
    }

    response = requests.get(page_url, headers=headers, timeout=20)
    response.encoding = 'utf-8'
    doc = html.fromstring(response.text)

    def is_valid_movie_detail(link):
        parts = link.strip('/').split('/')
        if len(parts) < 2 or parts[0] != 'movie':
            return False
        slug = parts[1]
        if not slug.split('-')[0].isdigit():
            return False
        return True

    movie_links = set()
    card_links = doc.xpath(
        '//div[contains(@class, "card")]//a[contains(@href, "/movie/")]/@href'
    )
    for link in card_links:
        if is_valid_movie_detail(link):
            movie_links.add(link)

    if not movie_links:
        list_links = doc.xpath(
            '//a[contains(@href, "/movie/") and @title]/@href'
        )
        for link in list_links:
            if is_valid_movie_detail(link):
                movie_links.add(link)

    if not movie_links:
        all_links = doc.xpath('//a[contains(@href, "/movie/")]/@href')
        for link in all_links:
            if is_valid_movie_detail(link):
                movie_links.add(link)

    full_urls = []
    for link in movie_links:
        if link.startswith('http'):
            full_urls.append(link)
        else:
            full_urls.append(TMDB_BASE_URL.rstrip('/') + link)

    print(f"从 {page_url} 提取到 {len(full_urls)} 个电影链接")
    return full_urls


def parse_movie_detail(url):
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
    }

    response = requests.get(url, headers=headers, timeout=20)
    response.encoding = 'utf-8'
    doc = html.fromstring(response.text)

    result = {
        'title': '', 'year': '', 'release_date': '',
        'genres': [], 'rating': '', 'runtime': '',
        'director': [], 'writers': [], 'cast': [], 'overview': '',
    }

    json_ld_scripts = doc.xpath('//script[@type="application/ld+json"]/text()')
    for script_text in json_ld_scripts:
        try:
            data = json.loads(script_text)
            if isinstance(data, dict) and data.get('@type') == 'Movie':
                result['title'] = data.get('name', '')
                result['overview'] = data.get('description', '')

                date_str = data.get('datePublished', '')
                if date_str:
                    result['release_date'] = date_str
                    result['year'] = date_str[:4]

                genres = data.get('genre', [])
                if isinstance(genres, list):
                    result['genres'] = genres
                elif isinstance(genres, str):
                    result['genres'] = [genres]

                rating_data = data.get('aggregateRating', {})
                if rating_data:
                    result['rating'] = str(rating_data.get('ratingValue', ''))

                duration = data.get('duration', '')
                if duration:
                    match = re.search(r'PT(?:(\d+)H)?(?:(\d+)M)?', duration)
                    if match:
                        h, m = match.groups()
                        if h and m:
                            result['runtime'] = f"{int(h)}小时{int(m)}分钟"
                        elif m:
                            result['runtime'] = f"{int(m)}分钟"
                        elif h:
                            result['runtime'] = f"{int(h)}小时"

                director = data.get('director', [])
                if isinstance(director, dict):
                    result['director'] = [director.get('name', '')]
                elif isinstance(director, list):
                    result['director'] = [d.get('name', '') for d in director if isinstance(d, dict)]

                author = data.get('author', [])
                if isinstance(author, dict):
                    result['writers'] = [author.get('name', '')]
                elif isinstance(author, list):
                    result['writers'] = [a.get('name', '') for a in author if isinstance(a, dict)]

                actors = data.get('actor', [])
                if isinstance(actors, list):
                    result['cast'] = [a.get('name', '') for a in actors if isinstance(a, dict)]

                break
        except (json.JSONDecodeError, KeyError, TypeError):
            continue

    if not result['title']:
        title_text = doc.xpath('//title/text()')
        if title_text:
            title = title_text[0].strip()
            match = re.match(r'(.+?)\s*[—–-]\s*The Movie Database', title)
            if match:
                full_title = match.group(1).strip()
                year_match = re.search(r'\((\d{4})\)', full_title)
                if year_match:
                    result['year'] = year_match.group(1)
                    result['title'] = full_title[:year_match.start()].strip()
                else:
                    result['title'] = full_title

    if not result['title']:
        og_title = doc.xpath('//meta[@property="og:title"]/@content')
        if og_title:
            result['title'] = og_title[0].strip()

    if not result['rating']:
        score_attr = doc.xpath('//div[contains(@class, "user_score_chart")]/@data-percent')
        if score_attr:
            result['rating'] = score_attr[0] + '%'

    if not result['runtime']:
        runtime_span = doc.xpath('//span[contains(@class, "runtime")]/text()')
        if runtime_span:
            result['runtime'] = runtime_span[0].strip()

    if not result['genres']:
        genre_links = doc.xpath('//span[contains(@class, "genres")]//a/text()')
        if genre_links:
            result['genres'] = [g.strip() for g in genre_links]

    if not result['overview']:
        overview_text = doc.xpath('//div[contains(@class, "overview")]//text()')
        if overview_text:
            result['overview'] = ' '.join(t.strip() for t in overview_text if t.strip())

    if not result['director']:
        director_names = doc.xpath('//*[@itemprop="director"]//span[@itemprop="name"]/text()')
        if director_names:
            result['director'] = [d.strip() for d in director_names]

    if not result['cast']:
        cast_names = doc.xpath('//ol[contains(@class, "people")]//li//a/text() | //div[contains(@class, "cast")]//a/text()')
        if cast_names:
            result['cast'] = [c.strip() for c in cast_names if c.strip()]

    result['director'] = [d for d in result['director'] if d]
    result['writers'] = [w for w in result['writers'] if w]
    result['cast'] = [c for c in result['cast'] if c]

    return result


def save_to_csv(movie_data_list, filename="top_rated_movies.csv"):
    fieldnames = [
        "电影名称", "年份", "上映时间", "类型", "评分",
        "时长", "导演", "作者", "主演", "简介"
    ]

    with open(filename, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for movie_data in movie_data_list:
            row = {
                "电影名称": movie_data.get("title", ""),
                "年份": movie_data.get("year", ""),
                "上映时间": movie_data.get("release_date", ""),
                "类型": ", ".join(movie_data.get("genres", [])) if movie_data.get("genres") else "",
                "评分": movie_data.get("rating", ""),
                "时长": movie_data.get("runtime", ""),
                "导演": ", ".join(movie_data.get("director", [])) if movie_data.get("director") else "",
                "作者": ", ".join(movie_data.get("writers", [])) if movie_data.get("writers") else "",
                "主演": ", ".join(movie_data.get("cast", [])[:5]) if movie_data.get("cast") else "",
                "简介": movie_data.get("overview", ""),
            }
            writer.writerow(row)

    print(f"共 {len(movie_data_list)} 部电影数据已保存到 {filename}")


def main():
    print("=" * 60)
    print("  TMDB 电影爬虫")
    print("=" * 60)

    all_movies = []

    if ENABLE_PAGINATION:
        print(f"\n[翻页模式] 从第 {START_PAGE} 页开始，最多爬取 {MAX_PAGES} 页")
        for page in range(START_PAGE, START_PAGE + MAX_PAGES):
            if page == 1:
                page_url = PAGE_URL
            else:
                if '?' in PAGE_URL:
                    page_url = f"{PAGE_URL}&page={page}"
                else:
                    page_url = f"{PAGE_URL}?page={page}"

            print(f"\n{'─' * 40}")
            print(f"正在获取第 {page} 页: {page_url}")
            movie_urls = get_movie_links_from_page(page_url)

            if not movie_urls:
                print(f"第 {page} 页无数据，翻页结束")
                break

            for i, url in enumerate(movie_urls, 1):
                print(f"  [{i}/{len(movie_urls)}] 正在解析: {url}")
                try:
                    movie_data = parse_movie_detail(url)
                    all_movies.append(movie_data)
                    print(f"    -> {movie_data.get('title', '未知')} ({movie_data.get('year', '')})")
                except Exception as e:
                    print(f"    -> 解析失败: {e}")
                    continue

                time.sleep(random.uniform(MIN_SLEEP, MAX_SLEEP))

            if page < START_PAGE + MAX_PAGES - 1:
                time.sleep(random.uniform(2, 4))

    else:
        print(f"\n[单页模式] 目标页面: {PAGE_URL}")
        movie_urls = get_movie_links_from_page(PAGE_URL)

        if not movie_urls:
            print("未获取到任何电影链接，请检查 URL 是否正确")
            return

        for i, url in enumerate(movie_urls, 1):
            print(f"[{i}/{len(movie_urls)}] 正在解析: {url}")
            try:
                movie_data = parse_movie_detail(url)
                all_movies.append(movie_data)
                print(f"  -> {movie_data.get('title', '未知')} ({movie_data.get('year', '')})")
            except Exception as e:
                print(f"  -> 解析失败: {e}")
                continue

            if i < len(movie_urls):
                time.sleep(random.uniform(MIN_SLEEP, MAX_SLEEP))

    if all_movies:
        save_to_csv(all_movies, OUTPUT_FILENAME)
        print(f"\n{'=' * 60}")
        print(f"完成！成功解析 {len(all_movies)} 部电影")
        print(f"结果已保存到: {OUTPUT_FILENAME}")
        print(f"{'=' * 60}")
    else:
        print("\n未能成功解析任何电影，请检查网络连接或页面结构是否变化")


if __name__ == '__main__':
    main()