import os
from dotenv import load_dotenv

from notion import get_notion_data

load_dotenv('env.notion')

NOTION_API_KEY = os.getenv('NOTION_API_KEY')
NOTION_ROOT_PAGE_ID = os.getenv('NOTION_ROOT_PAGE_ID')

if __name__ == "__main__":
    data = get_notion_data(NOTION_ROOT_PAGE_ID)

    # TODO: 테이블 스키마 설계 및 데이터 저장 로직 추가
    # 1. raw_note 테이블 -> 원본 백업을 위한 테이블
    # 2. note_block 테이블 -> 해당 날짜의 데이터를 블록 별로 저장
    # 3. note_chunk 테이블 -> 임베딩용으로 블록을 다시 묶는 테이블
    # 추가로 각 테이블에 들어갈 칼럼 추가 필요