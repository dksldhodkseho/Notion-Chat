# 노션 데이터 갖고오는 스크립트

import os
import json
from dotenv import load_dotenv
from notion_client import Client

load_dotenv('env.notion')

NOTION_API_KEY = os.getenv('NOTION_API_KEY')

notion = Client(auth=NOTION_API_KEY)

# 임시 테스트용 target_date 하드 코딩
# TODO: 프론트에서 요청이 오면 날짜 받아올 수 있도록 수정 or 매일 주기적 배치
target_date = "20261120"

def get_notion_raw_json(page_id):
    results = []
    start_cursor = None

    while True:
        kwargs = {'block_id': page_id}
        if start_cursor:
            kwargs['start_cursor'] = start_cursor
        
        data = notion.blocks.children.list(**kwargs)
        results.extend(data['results'])

        if not data['has_more']:
            break
        start_cursor = data['next_cursor']

    return results

def get_notion_data(page_id):
    results = get_notion_raw_json(page_id)

    child_page_ids_pages = []
    for child in results:
        child_page_ids_pages.append((child['id'], child['child_page']['title']))

    for id, title in child_page_ids_pages:
        if target_date == title:
            page_results = get_notion_raw_json(id)

            data = {
                'object': 'list',
                'results': page_results,
                'has_more': False,
                'next_cursor': None
            }
    return data