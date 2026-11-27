# THE SCAT DANCE · 곤지암 더스캣댄스

경기 광주시 곤지암 **더스캣댄스**의 공식 홈페이지입니다.

- 상호: 더스캣댄스 (THE SCAT DANCE)
- 주소: 경기 광주시 곤지암읍 곤지암로 19, 2층
- 원장: 장미정 (SBS 모닝와이드 소개 업체)
- 연락처: 010-9635-3223
- 인스타그램: [@thescatdance_piloxing_](https://www.instagram.com/thescatdance_piloxing_/)
- 프로그램: 줌바댄스 · 필록싱 · 바디스킬 릴리즈 · 바레 · 파운드핏 · 타바타

## 구조

```
index.html          랜딩페이지 (전체 콘텐츠 + SEO 메타 + JSON-LD)
styles.css          스타일 (반응형, 다크/라이트 섹션)
main.js             모바일 메뉴 · 스크롤 등장 · FAQ 아코디언
404.html            없는 주소 안내
robots.txt          크롤링 허용 + 사이트맵 위치
sitemap.xml         사이트맵
site.webmanifest    홈 화면 추가용 매니페스트
assets/             파비콘 · OG 이미지 · 앱 아이콘
tools/make_og.py    OG 이미지·아이콘 생성 스크립트 (수정 후 재실행)
```

## 수정 방법

- **문구·연락처 변경**: `index.html`에서 해당 텍스트를 고치고, 구조화 데이터(JSON-LD)의 같은 값도 함께 맞춰 주세요.
- **OG 이미지 다시 만들기**: `python3 tools/make_og.py` (Pillow 필요)
- **주소가 바뀔 때**: `index.html`의 `rel="canonical"`, Open Graph `og:url`, JSON-LD의 `@id`/`url`, `robots.txt`, `sitemap.xml`의 도메인을 모두 함께 바꿔 주세요.

## 배포

GitHub Pages(main 브랜치 루트)로 서비스합니다. 정적 파일만 사용하므로 별도 빌드가 필요 없습니다.
