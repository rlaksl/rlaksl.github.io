<div align="center">

# 김환희 · Backend Developer

프로젝트별 설계 결정과 검증 결과를 한곳에 정리했습니다.

<p><a href="https://rlaksl.github.io/"><img src="https://img.shields.io/badge/Portfolio%E2%80%82%E2%80%8B-rlaksl.github.io-D6EF66?style=flat-square&labelColor=26290E" alt="Portfolio"/></a>&nbsp;&nbsp;&nbsp;<a href="https://rlaksl.github.io/assets/portfolio.pdf"><img src="https://img.shields.io/badge/Portfolio%E2%80%82%E2%80%8B-PDF-FF8A1F?style=flat-square&labelColor=142438" alt="Portfolio PDF"/></a>&nbsp;&nbsp;&nbsp;<a href="https://github.com/rlaksl/rlaksl.github.io/wiki"><img src="https://img.shields.io/badge/Technical_Wiki%E2%80%82%E2%80%8B-설계_·_구현_기록-8FB0D4?style=flat-square&labelColor=142438" alt="Technical Wiki"/></a>&nbsp;&nbsp;&nbsp;<a href="https://github.com/rlaksl"><img src="https://img.shields.io/badge/GitHub%E2%80%82%E2%80%8B-rlaksl-F0E68C?style=flat-square&logo=github&logoColor=white&labelColor=26290E" alt="GitHub"/></a></p>

</div>

<br/>

## 🗂️ 구성

<b>01</b>&emsp;<b>build_site.py</b><br/>&emsp;&emsp;사이트 내용의 원본입니다. 실행하면 index.html을 생성합니다.

<b>02</b>&emsp;<b>index.html</b><br/>&emsp;&emsp;생성된 페이지입니다. 직접 수정하지 않고 build_site.py를 고쳐 다시 생성합니다.

<b>03</b>&emsp;<b>style.css · main.js</b><br/>&emsp;&emsp;화면 스타일과 동작입니다.

<b>04</b>&emsp;<b>assets/</b><br/>&emsp;&emsp;이미지, PDF, 파비콘 등 정적 파일입니다.

```
python build_site.py
```
