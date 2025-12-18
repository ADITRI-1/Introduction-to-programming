def open_file(file_name):
    with open(file_name, 'r') as file:
        lines = file.readlines()
    return lines
def adjacency_listt(file_name):
    pages = {}
    adjacency_list = {}
    lines = open_file(file_name)
    for line in lines:
        url_p, content_p = line.strip().split(":", 1)
        url, init_importance = url_p.split(",", 1)
        url = url.strip()
        init_importance = float(init_importance.strip())
        pages[url] = {
            'init_importance': init_importance,
            'overall_importance': 0.0
        }
        words = content_p.split()
        links = set()
        for word in words:
            if word.startswith("URL") and len(word) > 3 and word[3:].isdigit():
                linked_url = word.strip(",.")
                if linked_url != url:
                    links.add(linked_url)
        adjacency_list[url] = links
    return pages, adjacency_list
def calc(pages, adjacency_list):
    for page, data in pages.items():
        num_links = len(adjacency_list[page])
        if num_links > 0:
            dis_importance = data['init_importance'] / num_links
            for linked_page in adjacency_list[page]:
                if linked_page in pages:
                    pages[linked_page]['overall_importance'] += dis_importance
def sortt(pages):
    sorted_pages = list(pages.items())
    def compare_importance(page_tuple):
        return page_tuple[1]['overall_importance']
    sorted_pages.sort(key=compare_importance, reverse=True)
    return sorted_pages
def top_n_pages(pages, n):
    sorted_pages = sortt(pages)
    return sorted_pages[:n]
def run(file_name, N):
    pages, adjacency_list = adjacency_listt(file_name)
    calc(pages, adjacency_list)
    top_pages = top_n_pages(pages, N)
    print(f"Top {N} Pages by Overall Importance:")
    rank = 1
    for page, data in top_pages:
        print(f"Rank {rank}: {page} - Overall Importance: {data['overall_importance']}")
        rank += 1 
file_name = 'pages.txt'
N = 5
run(file_name, N)
# import os

# def _test():
#     test_file = "test_pages.txt"
#     test_data = """URL00, 0.5: This is page zero with links to URL01 URL02
# URL01, 0.3: Page one links to URL00 URL02
# URL02, 0.7: Page two links to URL00 URL01"""
    
#     try:
#         with open(test_file, 'w') as file:
#             file.write(test_data)
        
#         lines = open_file(test_file)
#         assert len(lines) == 3
#         pages, adj_list = adjacency_listt(test_file)
#         assert len(pages) == 3
#         assert pages['URL00']['init_importance'] == 0.5
#         assert 'URL01' in adj_list['URL00']
        
#         calc(pages, adj_list)
#         sorted_pages = top_n_pages(pages, 3)
#         assert len(sorted_pages) == 3
        
#         run(test_file, 2) 
                
#     except Exception as e:
#         print(f"Test failed: {e}")
#     finally:
#         if os.path.exists(test_file):
#             os.remove(test_file)
# _test()

