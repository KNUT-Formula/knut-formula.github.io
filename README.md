# KNUT Racing website

한국교통대학교 KNUT Racing 팀 홈페이지입니다. GitHub Pages로 게시합니다.

- 주소: https://knut-racing-team.github.io/
- `index.html`: 페이지 본문, 스타일, 스크립트, 한국어 번역표(맨 아래 스크립트의 `KO`)
- `img/`: 사진과 로고

`main` 브랜치에 올리면 1~2분 안에 사이트에 반영됩니다.
영문 문구를 고칠 때는 `KO`의 같은 문구도 함께 고쳐야 한국어 화면에 적용됩니다.

## 검색 노출

`index.html`, `ko/index.html`, `sitemap.xml`, `robots.txt`는 `tools/build.py`가 만듭니다. 직접 고치지 말고 원본 페이지를 고친 뒤 다시 실행합니다.

```
python3 tools/build.py 원본_index.html
```

검색 제목과 설명, Google Search Console 확인 코드(`VERIFY`)는 `tools/build.py` 위쪽에 있습니다.
