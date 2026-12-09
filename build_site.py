"""Builds index.html for the portfolio website. Content follows the PDF portfolio.

Edit the content in this file, then run: python build_site.py
"""
import os, re, sys, urllib.parse

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'index.html')
GH = 'https://github.com/rlaksl'
REPLANT = 'https://github.com/prgrms-be-adv-devcourse/beadv8_8_JustCommit_BE'
REPLANT_FE = 'https://github.com/prgrms-be-adv-devcourse/beadv8_8_JustCommit_FE'
SBX = 'https://github.com/rlaksl/financial-verification-sandbox'
TICKET = 'https://github.com/rlaksl/concert-ticketing-be'
STUDYO = 'https://github.com/rlaksl/studyO-backend'
STUDYO_FE = 'https://github.com/rlaksl/studyO-frontend'
WIKI = 'https://github.com/rlaksl/rlaksl.github.io/wiki'
STUDYO_DECK = 'https://www.figma.com/deck/wcNAN0dl7TiPoTO4TzYsaJ/StudyO-PPT?node-id=1-140&t=PI0KkJlneVQUEtio-1&scaling=min-zoom&content-scaling=fixed&page-id=0%3A1'
MMALL_PLAN = 'https://www.figma.com/proto/UG7itBeM6mzU3uAY8uKA7W/%ED%8F%AC%ED%8F%B4-%EA%B8%B0%ED%9A%8D%EC%84%9C--%EB%B0%9C%ED%91%9C-%EB%8C%80%EB%B3%B8?node-id=1-44&t=1QX3At6wkCADjdZJ-1&scaling=contain&content-scaling=fixed&page-id=0%3A1'
JN_SLIDES = 'https://docs.google.com/presentation/d/1kZLok7ghs3k1yS8DlzHbeXU9XlowPUsiCXJ1jTjBqGU'


def wiki(page):
    return WIKI + '/' + urllib.parse.quote(page.replace(' ', '-'))


def wdoc(page, anchor=''):
    """Link to the wiki page (and chapter anchor) that documents a topic."""
    return '<a href="%s%s">기술 문서</a>' % (wiki(page), '#' + anchor if anchor else '')


def pr(n):
    return '<a href="%s/pull/%d">PR #%d</a>' % (REPLANT, n, n)


def alt_table(rows, head=('검토한 대안', '미채택 이유')):
    body = ''.join('<tr><td>%s</td><td>%s</td></tr>' % r for r in rows)
    return '<table class="alt"><thead><tr><th>%s</th><th>%s</th></tr></thead><tbody>%s</tbody></table>' % (head[0], head[1], body)


def flow(lanes):
    """lanes: [(label, [step, ...], dashed?)] — last step of each lane is the result."""
    out = []
    for label, steps, *rest in lanes:
        chips = '<span class="fa">→</span>'.join('<span class="fc%s">%s</span>' % (' end' if i == len(steps) - 1 else '', st) for i, st in enumerate(steps))
        out.append('<div class="lane%s"><span class="fl">%s</span><div class="fs">%s</div></div>' % (' dashed' if rest and rest[0] else '', label, chips))
    return '<div class="flow">%s</div>' % ''.join(out)


def topic(title, sub, rows, src='', ba=None, fig='', table='', mine=False):
    """mine: a topic the author implemented in a team project (marked '본인 구현')."""
    r = ''.join('<dt>%s</dt><dd>%s</dd>' % (k, v) for k, v in rows)
    # Source links sit in their own row, aligned with the descriptions above, each marked with ↗.
    s = '<dl class="rows src-row"><dt></dt><dd>%s</dd></dl>' % src.replace('</a>', ' ↗</a>') if src else ''
    b = ''
    if ba:
        b = ('<div class="ba"><div class="as"><span class="tag">AS-IS</span><p>%s</p></div><span class="arr">→</span>'
             '<div class="to"><span class="tag">TO-BE</span><p>%s</p></div></div>') % ba
    badge = '<span class="own">본인 구현</span>' if mine else ''
    return '<div class="topic"><h4>%s%s</h4><p class="sub">%s</p>%s%s<dl class="rows">%s</dl>%s%s</div>' % (title, badge, sub, b, fig, r, table, s)


def yt(vid):
    return 'https://www.youtube.com/embed/%s' % vid


def figma(url):
    return 'https://www.figma.com/embed?embed_host=share&url=' + urllib.parse.quote(url, safe='')


def docs(items):
    """items: (label, embed_url, original_url). Buttons open a popup; GitHub links stay as new-tab links elsewhere.
    embed_url None marks a link that no longer works: shown as a disabled status button."""
    if not items:
        return ''
    def one(l, e, o):
        if e is None:
            return '<button type="button" class="doc off" aria-disabled="true">%s</button>' % l
        return '<button type="button" class="doc" data-embed="%s" data-src="%s" data-title="%s">%s</button>' % (e, o, l, l)
    return '<div class="docs">%s</div>' % ''.join(one(*x) for x in items)


GH_MARK = ('<svg class="gh-mark" viewBox="0 0 16 16" width="16" height="16" aria-hidden="true"><path fill="currentColor" d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.013 8.013 0 0016 8c0-4.42-3.58-8-8-8z"/></svg>')


def card(cid, label, role, repos, title, desc, result, tags, detail, doc_items=None):
    """label: '인원 | 기간'. role: 담당 (team projects only). repos: [(name, url)] shown top-right."""
    t = ''.join('<span>%s</span>' % x for x in tags)
    res = '<p class="result">%s</p>' % result if result else ''
    head = '<div class="label">%s</div>' % label
    if role:
        head += '<div class="label">담당 <span class="label-v">%s</span></div>' % role
    links = ''.join('<a class="gh" href="%s" target="_blank" rel="noopener">%s ↗</a>' % (u, n) for n, u in repos)
    top = '<div class="card-top"><div>%s</div><div class="repo">%s%s</div></div>' % (head, GH_MARK, links)
    # Topic shortcuts at the top of an opened card with three or more topics.
    heads = re.findall(r'<div class="topic"><h4>(.*?)(?:<span class="own">.*?</span>)?</h4>', detail)
    if len(heads) >= 3:
        n = [0]
        def _id(m):
            n[0] += 1
            return '<div class="topic" id="%s-t%d">' % (cid, n[0])
        detail = re.sub(r'<div class="topic">', _id, detail)
        nav = ''.join('<a href="#%s-t%d">%s</a>' % (cid, i + 1, h) for i, h in enumerate(heads))
        detail = '<nav class="toc" aria-label="이 카드의 토픽"><p class="toc-cap">이 카드의 토픽</p><div class="toc-list">%s</div></nav>' % nav + detail
    # An empty docs row keeps the toggle at the same height as cards that have buttons.
    d = docs(doc_items) or '<div class="docs" aria-hidden="true"></div>'
    return ('<details class="card" id="%s"><summary>%s<h3>%s</h3><p class="desc">%s</p>%s'
            '<div class="tags">%s</div>%s<span class="toggle"></span></summary><div class="detail">%s'
            '<div class="card-close-bar"><button type="button" class="card-close" title="접기" aria-label="카드 접기">↑</button></div></div></details>') % (cid, top, title, desc, res, t, d, detail)


def seats_fig(cols=24, rows=6, win=(2, 11)):
    cells = []
    for r in range(rows):
        for c in range(cols):
            cls = 'seat win' if (r, c) == win else 'seat'
            cells.append('<i class="%s" style="--d:%dms"></i>' % (cls, (r * cols + c) * 6))
    return ('<div class="seats-fig"><div class="seats" style="--cols:%d" role="img" aria-label="같은 좌석에 몰린 요청 중 한 건만 성공">%s</div>'
            '<div class="seats-legend"><div><b>19,000</b><span>서로 다른 사용자, 동일 좌석에 각 1회 요청</span></div>'
            '<div class="win-l"><b>1</b><span>임시 점유 성공</span></div>'
            '<div><b>18,999</b><span>HTTP 409 응답</span></div></div>'
            '<p class="seats-note">각 칸은 요청을 상징합니다.</p></div>') % (cols, ''.join(cells))


def msa_fig():
    mods = ['Member', 'Product', 'Market', 'Payment', 'Settlement', 'Notification']
    chip = lambda m, i: '<span class="mod%s" style="--i:%d">%s</span>' % (' mine' if m == 'Member' else '', i, m)
    left = ''.join(chip(m, i) for i, m in enumerate(mods))
    right = ''.join(chip(m, i) for i, m in enumerate(mods))
    return ('<div class="msa-fig" role="img" aria-label="한 애플리케이션 안의 6개 모듈이 각자 DB를 가진 6개 서비스로 분리">'
            '<div class="msa-side"><p class="msa-cap">모듈러 모놀리스 · 배포 1개</p><div class="monolith">%s</div></div>'
            '<span class="msa-arr">→</span>'
            '<div class="msa-side"><p class="msa-cap">MSA · 서비스 6개</p><div class="svcs">%s</div></div>'
            '</div>') % (left, right)


def arch_fig():
    """REPLANT system architecture, from docs/overview.md · services/*.md · infra/deploy.md (commit 466ec74)."""
    b = lambda name, note='', cls='': '<span class="ab%s">%s%s</span>' % (' ' + cls if cls else '', name, '<small>%s</small>' % note if note else '')
    row = lambda label, inner, cls='': '<div class="arch-row"><span class="arch-l">%s</span><div class="arch-c%s">%s</div></div>' % (label, ' ' + cls if cls else '', inner)
    arr = '<i class="arch-a">→</i>'
    svcs = [('Member', '회원 · 토큰 발급', 'mine'), ('Product', '상품 · 품종 · 검색'), ('Market', '주문 · Saga · <mark>리뷰</mark>'),
            ('Payment', '예치금 · 결제'), ('Settlement', '정산'), ('Notification', '알림 · SSE'), ('AI', '분리 후 추가', 'later')]
    return ('<div class="arch" role="img" aria-label="Nginx와 API Gateway를 거쳐 6개 서비스와 분리 후 추가된 AI 서비스로 요청이 가고, 서비스 사이는 내부 REST와 Kafka로 통신하며 서비스별 DB를 쓰는 구조">'
            + row('진입', b('클라이언트', '웹 브라우저') + arr + b('Nginx', '리버스 프록시') + arr + b('API Gateway', 'JWT 1차 검증 · 요청 수 제한', 'gw'), 'line')
            + row('서비스', ''.join(b(*s) for s in svcs), 'svc')
            + row('통신', b('동기 · 내부 REST', '/internal/v1 · Gateway 미경유') + b('비동기 · Kafka', 'Outbox로 발행 · 받는 쪽 upsert'), 'two')
            + row('데이터', b('PostgreSQL', '인스턴스 1개 · 서비스별 DB와 계정') + b('Redis', '토큰 폐기 시각 · 인증번호 · 요청 수')
                  + b('OpenSearch', '상품 검색') + b('pgvector', '품종 의미 검색'), 'four')
            + row('운영', b('앱 서버', 'Compose 5개 · K3s(Gateway · Market 2파드, AI)') + b('관측', 'Loki · Tempo · Prometheus · Grafana'), 'two')
            + '</div>')


def erd_fig():
    """member_db tables, from services/member Flyway V1–V10 (key columns only)."""
    def t(name, cols, cls=''):
        li = ''.join('<li><span>%s</span><em>%s</em></li>' % c for c in cols)
        return '<div class="et%s"><b>%s</b><ul>%s</ul></div>' % (' ' + cls if cls else '', name, li)
    member = t('member', [('id', 'PK'), ('email · nickname · phone', 'UNIQUE'), ('provider · provider_id', 'UNIQUE'),
                          ('account_no_enc', 'AES-GCM'), ('account_hash', 'HMAC · UNIQUE'), ('token_version', '인증 버전'),
                          ('role · status', 'CHECK')], 'core')
    rel = lambda card, tbl: '<div class="er"><span class="ec">%s</span>%s</div>' % (card, tbl)
    return ('<div class="erd" role="img" aria-label="member 테이블을 중심으로 seller 1:1, address · 토큰 폐기 · 카카오 연결 해제 기록 1:N, 탈퇴 기록과 outbox는 FK 없음">'
            '<p class="erd-db">member_db · 회원</p><div class="erd-main">%s</div><div class="erd-rel">%s</div>'
            '<div class="erd-free"><p class="erd-cap">FK 없음</p>%s</div></div>') % (
        member,
        rel('1 : 1', t('seller', [('member_id', 'PK · FK'), ('intro', ''), ('review_consent_version', '')]))
        + rel('1 : N', t('address', [('member_id', 'FK'), ('is_default', '기본 1개'), ('zipcode · address1', '')]))
        + rel('1 : N', t('member_token_revocation', [('member_id', 'FK'), ('cutoff_at', '폐기 시각'), ('status', 'PENDING → RECORDED')]))
        + rel('1 : N', t('member_kakao_unlink_receipt', [('member_id', 'FK · NULL 허용'), ('status · resume_state', '처리 단계'), ('lease_until', '처리권')])),
        t('member_withdrawal_record', [('email_hash · phone_hash', 'HMAC'), ('withdrawn_at', '30일 보관')])
        + t('outbox_event', [('id', 'UUID'), ('topic · payload', ''), ('status', '발행 대기')]))


def review_erd():
    """market_db review tables, from services/market Flyway V13."""
    def t(name, cols, cls=''):
        li = ''.join('<li><span>%s</span><em>%s</em></li>' % c for c in cols)
        return '<div class="et%s"><b>%s</b><ul>%s</ul></div>' % (' ' + cls if cls else '', name, li)
    return ('<div class="erd" role="img" aria-label="review 테이블과 review_tag 1:N, 주문과는 FK 없이 seller_order_id UNIQUE">'
            '<p class="erd-db">market_db · 리뷰</p><div class="erd-main">%s</div><div class="erd-rel"><div class="er"><span class="ec">1 : N</span>%s</div></div></div>') % (
        t('review', [('id', 'PK'), ('seller_order_id', 'UNIQUE · FK 없음'), ('order_id · buyer_id · seller_id', '작성 시 복사'),
                     ('rating', '0.5 ~ 5.0'), ('content', '10 ~ 300자'), ('deleted_at', '소프트 삭제')], 'core'),
        t('review_tag', [('review_id · tag', '복합 PK'), ('review_id', 'FK')]))


def studyo_erd():
    """StudyO role model, from MyBatis mappers (Study*Mapper.xml · GroupMapper.xml) and DTOs, commit efae3db. No DDL in repo."""
    def t(name, cols, cls=''):
        li = ''.join('<li><span>%s</span><em>%s</em></li>' % c for c in cols)
        return '<div class="et%s"><b>%s</b><ul>%s</ul></div>' % (' ' + cls if cls else '', name, li)
    users = t('users', [('id', 'PK'), ('user_id', '로그인 ID'), ('nickname', '서비스 닉네임'), ('global_role', 'USER · ADMIN')])
    member = t('study_membership', [('id', 'PK'), ('user_id', '→ users'), ('group_id', '→ study_groups'),
                                    ('member_role', 'ADMIN · MEMBER'), ('nickname', '스터디별 닉네임'),
                                    ('membership_status', 'ACTIVE · INACTIVE'), ('joined_at · left_at', '')], 'core')
    groups = t('study_groups', [('group_id', 'PK'), ('group_name', ''), ('max_members', ''), ('group_owner_id', '→ users')])
    return ('<div class="erd3" role="img" aria-label="users 1:N study_membership N:1 study_groups. 역할과 닉네임은 study_membership에 있음">'
            '%s<span class="ec3">1 : N</span>%s<span class="ec3">N : 1</span>%s</div>') % (users, member, groups)


def api_table(rows):
    body = ''.join('<tr><td>%s</td><td>%s</td></tr>' % r for r in rows)
    return '<table class="alt api"><thead><tr><th>영역</th><th>경로 (외부 API는 /api/v1/ 뒤)</th></tr></thead><tbody>%s</tbody></table>' % body


REPLANT_API_GUIDE = 'https://shiny-phosphorus-756.notion.site/42258baf23c6815dadeef1961537ee9f'

SEATS = seats_fig()


replant = card(
    'replant', '5인 → 4인 팀 프로젝트 | 2026.09 - 11', '회원 · 리뷰 · 공통 인증 · 메시징',
    [('Backend', REPLANT), ('Frontend', REPLANT_FE)], 'REPLANT',
    'C2C 식물 거래 플랫폼입니다. Spring Modulith 기반 모듈러 모놀리스를 6개 서비스로 나누는 과정에서 회원 도메인 · 리뷰 · 공통 인증 · 메시징 모듈을 맡았습니다.',
    '서비스가 분리되어도 인증과 데이터의 일관성을 유지하는 설계',
    ['Java', 'Spring Boot', 'PostgreSQL', 'Redis', 'Kafka'],
    topic('모듈러 모놀리스에서 MSA로', 'Member · Product · Market · Payment · Settlement · Notification', fig=msa_fig(), rows=[
        ('구조', 'API Gateway에서 JWT를 검증하고, 서비스마다 DB를 논리적으로 분리했습니다.'),
        ('통신', '동기 조회는 내부 REST API, 상태 전파는 Kafka와 Outbox 기반 이벤트로 처리합니다.'),
        ('담당', '회원 도메인 · 리뷰 · 공통 인증 · 메시징 모듈 · MSA 전환 참여'),
    ], src='%s · %s · %s · %s' % (pr(269), pr(312), pr(350), wdoc('모노레포(Gradle 멀티 프로젝트) 구성 기록')))
    + topic('시스템 아키텍처', '요청은 Gateway에서 한 번, 서비스에서 한 번 더 검증합니다', fig=arch_fig(), rows=[
        ('인증', 'member가 RS256 개인키로 발급하고, Gateway와 각 서비스는 공개키로 검증합니다.'),
        ('데이터', '한 PostgreSQL 인스턴스 안에서 서비스마다 DB와 계정을 나누고, 다른 서비스 DB를 참조하는 FK를 두지 않습니다.'),
    ], src=wdoc('Spring Security · JWT 인증인가 설계', 'section-3'))
    + topic('담당 도메인 ERD · API', 'member_db 7개 테이블 · market_db 리뷰 2개 테이블', fig=erd_fig() + review_erd(), rows=[
        ('설계', '탈퇴 기록은 member_id 없이 HMAC만 남겨, 익명화한 뒤에도 30일 재가입 제한을 확인합니다. 계좌는 암호문과 HMAC 비교값을 함께 저장합니다.'),
        ('리뷰', '판매자 주문당 1건을 seller_order_id UNIQUE로 보장해 동시에 써도 1건만 저장하고, 삭제는 소프트 삭제로 처리해 다시 쓸 수 없게 했습니다.'),
        ('API', '회원 · 리뷰 외부 API와 payment용 내부 API 1개. 요청 · 응답 · 오류 코드는 <a href="%s" target="_blank" rel="noopener">API 가이드</a>에 정리했습니다.' % REPLANT_API_GUIDE),
    ], table=api_table([
        ('인증', 'auth/email/send · auth/email/verify · auth/login · auth/logout · auth/reissue · auth/passwordResets · auth/accountReminders'),
        ('가입', 'users · users/social · users/nicknameAvailability · users/phoneAvailability'),
        ('내 정보', 'users/me · users/me/nickname · users/me/password · users/me/addresses'),
        ('계좌', 'users/me/account/verifications · users/me/account/changeTokens · users/me/account'),
        ('판매자', 'sellers · sellers/{sellerId} · sellers/me/intro · sellers/consent-policy'),
        ('탈퇴', 'users/me/withdrawal · users/me/withdrawal/verifications · users/me/withdrawal/tokens · webhooks/kakao/unlink'),
        ('리뷰', 'reviews · reviews/summary · reviews/me · reviews/writable · reviews/orders/{orderId} · reviews/{reviewId}'),
        ('내부', 'GET /internal/v1/members/{memberId}/account — payment 인출 신청 시'),
    ]), mine=True)
    + topic('인증 상태 변경 뒤 기존 토큰 차단', '탈퇴 · 비밀번호 변경 뒤에도 남은 토큰은?', ba=('인증 상태가 바뀌어도 기존 Access가 만료 전까지 통과', '폐기 시각으로 Access, 인증 버전으로 Refresh를 거부'),
          fig=flow([('Access', ['Access 발급 (iat 기록)', '폐기 시각 기록 → Redis', 'Gateway: iat ≤ 폐기 시각', '기존 Access 거부']),
                    ('Refresh', ['Refresh 저장 (인증 버전 포함)', '인증 버전 +1 (DB)', '기존 Refresh로 재발급 요청', '버전 불일치 → 거부'])]),
          table=alt_table([('JPA @Version으로 인증 버전', '인증과 무관한 회원 정보 수정에도 버전이 올라 Refresh가 무효화됨'),
                           ('커밋 전에 Redis 기록', '롤백되면 폐기하지 않은 회원의 토큰이 막힘'),
                           ('앱 서버 시계로 iat · 끊은 시각', '서버 간 시계 차이만큼 순서가 어긋날 수 있음'),
                           ('폐기 때 Refresh 전부 삭제', '폐기 직후 새로 로그인해 받은 Refresh까지 지울 수 있음'),
                           ('작업을 잡은 채 Redis 호출', 'Redis를 기다리는 동안 DB 트랜잭션을 열어 둠')]),
          rows=[
        ('문제', '인증 상태가 바뀌어도 이미 발급된 Access가 만료 전까지 통과했습니다.'),
        ('결정', '<b>폐기 시각으로 Access를, 인증 버전으로 Refresh를 막습니다.</b> Gateway는 iat가 폐기 시각보다 이전인 Access를 거부하고, Refresh는 인증 버전이 다르면 재발급을 거부합니다.'),
        ('대안 비교', 'JPA @Version은 인증과 무관한 수정에도 Refresh를 무효화하고, 커밋 전 Redis 기록은 롤백 시 정상 회원을 막아서 채택하지 않았습니다.'),
        ('보완', 'Redis 기록이 실패해도 DB 변경과 같은 트랜잭션에 저장한 폐기 작업을 재처리합니다 (10초 간격 · 실패 시 10초 → 30초 → 1분).'),
    ], src='%s · %s · %s · ADR 0022 · %s' % (pr(271), pr(312), pr(455), wdoc('Spring Security · JWT 인증인가 설계', 'section-4')), mine=True)
    + topic('같은 초 401을 정상 발급으로', '폐기와 같은 초에 로그인하면 왜 401일까?', ba=('폐기와 같은 초에 발급한 정상 Access도 401', '발급 초 &gt; 최근 폐기 초를 보장해 정상 발급'),
          table=alt_table([('Gateway 규칙을 iat &lt; 끊은 시각으로', '폐기보다 먼저 발급된 같은 초 Access가 통과'),
                           ('iat를 다음 초로 기록', '실제 발급 시각과 다른 값이 토큰에 남음'),
                           ('회원 잠금을 쥔 채 대기', '같은 회원의 다른 요청을 막고 DB 연결 점유'),
                           ('시도 3회', '대기 상한 합 11초 &gt; Gateway 기본 타임아웃 10초')]),
          rows=[
        ('문제', 'Gateway는 iat ≤ 끊은 시각인 Access를 거절해, 폐기와 같은 초에 정상 발급한 Access도 401을 받았습니다.'),
        ('결정', '<b>규칙은 그대로, 발급 시점을 보장합니다.</b> DB 기준 발급 초가 최근 폐기 초보다 클 때만 발급하고, 아니면 롤백 → 잠금 밖 대기(최대 1초) → 재시도합니다.'),
        ('검증', 'member 전체 테스트 711개 통과 (로컬 · 실패 0 · 건너뜀 0). Gateway를 통한 실제 HTTP 통과는 테스트 범위 밖입니다.'),
    ], src='%s · ADR 0032 · %s' % (pr(641), wdoc('Spring Security · JWT 인증인가 설계', 'section-4')), mine=True)
    + topic('암호화한 계좌로도 중복 등록 차단', '암호화하면서 중복을 검증할 수 있을까?', ba=('무작위 IV 암호문은 매번 달라 비교 불가', 'HMAC 비교값 + DB UNIQUE로 동시 등록까지 거부'),
          table=alt_table([('AES 암호문끼리 비교', 'nonce가 매번 달라 같은 계좌를 판별할 수 없음'),
                           ('일반 SHA-256', '비밀키가 없어 계좌번호 대입 공격을 고려해야 함'),
                           ('사전 조회만', '동시 요청에 취약'),
                           ('DB UNIQUE만', '일반 중복도 제약 예외 처리까지 진행')]),
          rows=[
        ('문제', '무작위 IV를 쓰는 암호문은 같은 계좌번호라도 매번 달라 직접 비교할 수 없습니다.'),
        ('결정', '<b>복원은 AES-256-GCM으로, 중복 비교는 HMAC-SHA256으로 — 키와 책임을 나눕니다.</b> 동시 등록 요청은 DB UNIQUE가 최종 거부합니다.'),
        ('검증', 'member 테스트 520개 통과(+50, 로컬). 실제 PostgreSQL UNIQUE 제약과 일회용 토큰 재사용 방지를 통합 테스트로 확인했습니다.'),
        ('한계', '외부 계좌 인증 API를 쓰지 않아 계좌 실존 · 예금주 일치 · 소유 여부는 검증하지 않습니다.'),
    ], src='%s · %s' % (pr(489), wdoc('계좌 변경 및 HMAC 기반 중복 검증')), mine=True)
    + topic('Kafka 이벤트 속 민감정보를 필드 단위로 암호화', '서비스 사이를 오가는 민감정보는 누가 지킬까?', rows=[
        ('결정', '<b>이벤트 필드 단위 암호화.</b> AES-256-GCM, 랜덤 IV, 키 버전과 AAD로 암호문과 접두사의 위변조를 검증합니다.'),
        ('키 교체', '현재 키로 암호화하고, 접두사의 키 버전으로 복호화해 이전 키로 만든 암호문도 읽습니다.'),
        ('검증', 'EventFieldCipher 단위 테스트 9개 (변조 · 형식 오류 · 키 교체 · 민감정보 미노출)'),
    ], src=pr(375), mine=True)
    + topic('거래가 남은 회원은 탈퇴를 막는다', '분산 환경의 회원 탈퇴 — Fail-closed', rows=[
        ('결정', '<b>세 서비스가 모두 허용할 때만 탈퇴합니다.</b> Market · Payment · Settlement를 병렬 조회하고, 모두 ALLOWED일 때만 진행하는 Fail-closed 정책입니다.'),
        ('트랜잭션', '외부 호출 동안 DB 잠금을 쥐지 않고, 최종 트랜잭션에서 상태와 인증 버전을 다시 확인합니다.'),
        ('장애 실험', '로컬 측정(PR #655, 미병합): 정상 탈퇴 10/10 성공 · 평균 127ms · 직후 기존 Access 401. Settlement 오류 · 지연은 503 후 재시도 성공.'),
    ], src='%s · %s · %s · %s · ADR 0028 · %s' % (pr(454), pr(530), pr(544), pr(566), wdoc('회원 탈퇴 및 개인정보 익명화 · 재가입 제한')), mine=True),
    doc_items=[('결과보기 · 서비스 종료', None, None),
               ('시연영상', yt('cV29dyGJ68o'), 'https://www.youtube.com/watch?v=cV29dyGJ68o'),
               ('발표자료', 'assets/replant-report.pdf', 'assets/replant-report.pdf')])

sandbox = card(
    'sandbox', '개인 프로젝트 | 2026.11 - 현재 | <span class="wip">개발 진행 중</span>', None,
    [('Backend', SBX)], '금융 인증 API 샌드박스',
    'REPLANT에서 확인하지 못한 계좌 실존 · 소유 여부를 직접 다뤄 보려고 시작한 모의 금융 인증 API입니다. 지금은 Phase 0(요구사항 · 위협 모델 · 개발 환경 구축) 단계로, 앱 코드는 아직 작성 전입니다.',
    '3개 플랫폼 배포물 검증 · 병합 차단 확인',
    ['위협 모델', 'GitHub Actions', 'Rulesets', 'Sigstore'],
    topic('코드보다 먼저, 무엇을 지켜야 하나?', '요구사항과 위협 모델을 먼저 정의', [
        ('결정', '위협별 방어 목표를 요구사항에 연결하고, 기술 후보와 PoC 판정 기준을 문서화했습니다.'),
        ('보호 대상', '고객사 인증 정보, 가상 계좌 정보, 인증 결과, 키와 감사 정보'),
        ('현황', '위협 모델 · 요구사항은 문서화 완료. 보안 요구사항의 애플리케이션 실행 검증은 미수행입니다.'),
    ], src='<a href="%s/blob/main/docs/status.md">docs/status.md</a>' % SBX)
    + topic('아직 정하지 않은 것을 어떻게 관리할까?', '결정 대장', [
        ('방식', '후보를 확정된 구현으로 표현하지 않고, 결정 · 미해결 쟁점 · 검증 상태를 구분해 기록합니다.'),
        ('현재', '고객사 인증 private_key_jwt · 등록 정보 보호는 우선 후보, 토큰 형식 · 재전송 저장소는 비교 중입니다.'),
    ])
    + topic('보안 도구의 배포물과 무결성 검증', 'Betterleaks 도입 과정', [
        ('절차', '공식 릴리스 → Sigstore 서명 · 릴리스 증명 → 서명된 체크섬과 SHA-256 대조 → 실행 파일 고정 해시 · 버전 확인. 불일치나 검사 오류는 실패로 처리합니다.'),
        ('검증', 'macOS arm64(설치 스크립트) · Windows x64(같은 관문으로 수동) · Linux x64(CI)에서 통과. SLSA 빌드 출처와 외부 통신 여부는 미검증입니다.'),
    ], src='<a href="%s/blob/main/docs/process/ci-cd.md">docs/process/ci-cd.md</a> · ADR-0001' % SBX)
    + topic('Git Hook과 CI를 활용한 다층 보안 통제', '로컬 검사는 우회될 수 있으므로',
          fig=flow([('정상 경로', ['개발자 변경', 'Git Hook (pre-commit · pre-push)', 'Push → GitHub Actions 독립 검사', 'Rulesets: 조건 충족 시 병합']),
                    ('Hook 우회', ['--no-verify 등으로 Hook 건너뜀', 'GitHub Actions가 다시 검사', 'Rulesets가 병합 거부'], True)]),
          rows=[
        ('구조', 'pre-commit · pre-push로 로컬 검사 → Push 후 GitHub Actions가 다시 검사 → Rulesets가 필수 검사 · 리뷰 대화 해결 시에만 병합을 허용합니다.'),
        ('검증', 'Windows Hook 차단, Hook 우회 후 CI 탐지(합성 비밀값), 필수 검사 실패 · 미해결 대화 PR의 병합 거부를 확인했습니다.'),
        ('남은 검증', 'Push Protection 실제 차단 · Tag Ruleset 실제 동작 · PR 검사 약화 방지의 CI 동작은 미검증이며, 애플리케이션 PoC는 미착수입니다.'),
    ], src='<a href="%s/issues/9">Issue #9</a> · PR #21–#25' % SBX))

ticket = card(
    'ticket', '개인 프로젝트 | 2025.12 시작 · 2026.12 개선 및 재검증', None,
    [('Backend', TICKET)], '티켓 예매 시스템',
    '병원 예약 시스템을 만들며 겪은 중복 예약 문제를 계기로, 한 좌석에 요청이 몰려도 한 명만 점유할 수 있는 예매 시스템을 만들었습니다. KOPIS 공식 API에서 가져온 실제 공연을 둘러보고, 대기열부터 좌석 선택과 예매 확정까지 이어지는 체험 흐름을 구현했습니다.',
    '서로 다른 19,000명이 같은 좌석에 요청해 임시 점유 성공 1건',
    ['Java 17', 'Spring Boot', 'JPA', 'MySQL', 'Redis', 'WebSocket', 'JMeter', 'KOPIS Open API'],
    topic('동일 좌석 요청 19,000건, 중복 점유 0건', '한 좌석을 여러 사용자가 요청해도 최종 점유자는 한 명만 남았습니다.', fig=SEATS, rows=[
        ('방식', 'JPA @Version으로 같은 좌석의 상태 변경을 제어했습니다. 이미 점유된 좌석이나 커밋 시점의 버전 충돌은 HTTP 409로 반환하도록 처리했습니다.'),
        ('결과', '서로 다른 사용자 19,000명이 같은 좌석을 한 번씩 요청했습니다. 임시 점유 성공 1건, 409 18,999건, 500 및 연결 오류 0건이었고, MySQL에서 최종 점유자 한 명을 확인했습니다.'),
        ('조건', 'JMeter 5.6.3으로 TCP 연결 19,000개를 미리 열고 공통 시작 신호를 보냈습니다. 첫 요청과 마지막 요청의 시작 간격은 약 2.88초였습니다. 이 경합 시험에서만 입장 정원을 19,000명으로 설정했습니다.'),
    ], src=' · '.join('<a href="%s">%s</a>' % (u, l) for l, u in [
        # GitHub's file page cannot show the 2.2 MB JTL, so it links to the raw file.
        ('JMeter 원본', 'https://raw.githubusercontent.com/rlaksl/concert-ticketing-be/main/docs/benchmarks/same-seat-19000/burst-results.jtl'),
        ('대시보드', TICKET + '/blob/main/docs/benchmarks/same-seat-19000/jmeter-dashboard.png'),
        ('MySQL 확인 결과', TICKET + '/blob/main/docs/benchmarks/same-seat-19000/db-verification.txt')]))
    + topic('대기열은 입장을 제한하고 DB는 좌석 점유를 보장', '대기열 정원 준수와 동일 좌석의 중복 점유 방지를 별도 시나리오로 검증했습니다.', rows=[
        ('입장 제어', 'Redis Sorted Set으로 대기 순서를 관리하고, Lua 스크립트에서 정원 확인과 입장 처리를 한 번에 수행합니다. 기본 입장 정원은 회차당 1,000명입니다. 좌석을 요청할 때는 입장 토큰과 실제 입장 만료 시각을 함께 확인합니다.'),
        ('대기열 검증', '기본 정원에서 19,000명이 진입을 요청했고, 전원 응답을 받았습니다. Redis에서 입장 1,000명 · 대기 18,000명을 확인했습니다.'),
        ('실시간 좌석 상태', 'DB 커밋이 끝난 뒤 좌석 버전을 WebSocket 알림에 담았습니다. 화면은 이미 반영한 버전보다 오래된 알림을 무시해, 늦게 도착한 취소 알림이 새 예약 상태를 덮어쓰는 문제를 막습니다.'),
    ], src='<a href="%s#readme">티켓 예매 저장소 README</a>' % TICKET)
    + topic('실제 공연 정보로 이어지는 자체 예매 체험', 'KOPIS에서 가져온 공연을 선택하고, 같은 사이트에서 예매 확정까지 체험합니다.', rows=[
        ('공연 수집', 'KOPIS 공식 API에서 공연명 · 공연장 · 기간 · 장르를 가져와 MySQL에 저장했습니다. 공급원과 외부 공연 ID를 기준으로 기존 공연을 갱신합니다. 목록과 상세는 저장된 데이터를 읽으므로 KOPIS 호출에 실패해도 기존 목록을 볼 수 있습니다.'),
        ('예매 체험', 'KOPIS 공연 한 건에 자체 체험 회차 1개와 좌석 30개를 연결했습니다. 대기열 진입부터 좌석 임시 점유와 예매 확정까지 실행했고, 공연 정보를 다시 수집해도 기존 체험 회차와 좌석 상태가 유지되는 것을 확인했습니다.'),
        ('화면 표시', '실제 공연 정보와 체험용 회차 · 좌석을 화면에서 구분했습니다. 외부에서 가져온 제목과 공연장 이름은 텍스트로 렌더링합니다.'),
    ], src='<a href="%s/tree/feat/kopis-concert-integration">KOPIS 연동 구현 브랜치</a>' % TICKET))

studyo = card(
    'studyo', '6인 팀 프로젝트 | 2025.07 - 08', '팀장 · 기획 · 디자인 · 풀스택',
    [('Backend', STUDYO), ('Frontend', STUDYO_FE)], 'StudyO',
    '스터디 협업 플랫폼입니다. 팀장으로 기획 · 디자인 · 풀스택 개발을 맡았습니다.',
    '스터디 단위 권한 모델 구현',
    ['Spring Boot', 'MyBatis', 'Oracle', 'React', 'AWS EC2', 'GitHub Actions'],
    topic('한 회원이 스터디마다 다른 역할을 갖도록', '한 사람이 스터디마다 다른 역할이라면?', ba=('users에 role을 두어 스터디별 역할 불가', 'study_membership에 member_role을 두어 스터디 단위 권한'), fig=studyo_erd(), rows=[
        ('문제', 'users에 role과 nickname을 저장하면 같은 사용자가 여러 스터디에서 서로 다른 역할을 갖기 어렵습니다.'),
        ('결정', '<b>역할을 회원이 아닌 소속에 둡니다.</b> users 1 : N study_membership N : 1 study_groups 구조로, study_membership에 member_role · nickname을 둡니다.'),
        ('구현', 'Service 계층 인가와 MyBatis 동적 SQL로 스터디별 권한과 조회 조건을 검증합니다.'),
    ], src='<a href="%s">studyO-backend</a>' % STUDYO),
    doc_items=[('시연영상', yt('YQAbBxCMgDo'), 'https://www.youtube.com/watch?v=YQAbBxCMgDo'),
               ('발표자료', figma(STUDYO_DECK), STUDYO_DECK)])

others = [('병원 예약 시스템', '2025.11–12 · 개인 · Spring Boot · JPA · Oracle', '공통 운영 시간을 설정 파일로 분리해 의사 스케줄 30행을 휴무일 컬럼 하나로 줄이고, 30분 단위 예약 가능 시간을 계산', GH + '/spring-reservation-project', []),
          ('M-MALL', '2025.09–10 · React · Supabase · PostgreSQL', '배포 환경별 이메일 인증 리다이렉트 및 프로필 생성 흐름 개선', 'https://github.com/MMALL-Dev-Project/M-MALL', [('기획 의도', figma(MMALL_PLAN), MMALL_PLAN), ('결과보기', 'https://mmall-dev-project.github.io/M-MALL/', 'https://mmall-dev-project.github.io/M-MALL/')]),
          ('JavaNyang', '2025.05–07 · React · Supabase · PostgreSQL', '실시간 퀴즈 대전, 이벤트 구독 및 게임 상태 동기화', GH + '/JavaNyang', [('시연영상', yt('uUBhM42BH-0'), 'https://www.youtube.com/watch?v=uUBhM42BH-0'), ('발표자료', JN_SLIDES + '/preview', JN_SLIDES + '/edit?usp=sharing'), ('결과보기', 'https://hyunsuplee.github.io/JavaNyang/', 'https://hyunsuplee.github.io/JavaNyang/')]),
          ('RocketBookstore', '2025.03–04 · JSP · Oracle', '관리자 페이지 및 재고관리 기능 구현', GH + '/RocketBookstore', [])]
other_html = ''.join('<li><div><b>%s</b><span>%s</span></div><div>%s%s</div><a class="gh" href="%s" target="_blank" rel="noopener">GitHub ↗</a></li>' % (n, m, d, docs(dl), g) for n, m, d, g, dl in others)

education = [('프로그래머스 데브코스 심화', '2026.09–11 | 344시간', 'Spring AI와 MSA를 활용한 백엔드 개발'),
             ('프로젝트 기반 풀스택 개발자 취업캠프', '2025.01–08 | 1206시간', 'Java · Spring Boot · Oracle 백엔드 개발, React 프론트엔드, AWS 배포'),
             ('학점은행제 컴퓨터공학 학사과정', '2025.04 - 진행 중', '자료구조, 알고리즘, 운영체제, 데이터베이스, 컴퓨터네트워크, 인터넷보안 외 21과목 이수')]
# Same list layout as 이전 프로젝트 (.other); the empty last cell keeps its three-column grid.
edu_html = ''.join('<li><div><b>%s</b><span>%s</span></div><div>%s</div><i></i></li>' % e for e in education)

notes = [('Architecture', '모노레포(Gradle 멀티 프로젝트) 구성 기록'), ('Architecture', '공통 Outbox 모듈 멘토링 코드 리뷰'),
         ('Auth & Security', 'Spring Security · JWT 인증인가 설계'), ('Auth & Security', '카카오 소셜 로그인 및 연결 해제 웹훅 구현 기록'),
         ('Implementation', '계좌 변경 및 HMAC 기반 중복 검증'), ('Implementation', '인증 메일 비동기 발송 설계 및 구현'),
         ('Implementation', '회원 탈퇴 및 개인정보 익명화 · 재가입 제한')]
notes_html = ''.join('<li><a href="%s"><span class="cat mono">%s</span><span class="title">%s</span><span class="go">↗</span></a></li>' % (wiki(t), c, t) for c, t in notes)

principles = [('근거 기반 기술 선택', '공식 명세와 라이브러리 소스코드를 확인하고 대안을 비교합니다.<br>ADR을 통해 기술 선택의 근거와 트레이드오프를 기록합니다.'),
              ('실패 경로 우선 검토', '정상 동작뿐 아니라 동시성, 장애, 타임아웃, 경계 조건을 검증합니다.<br>문제 재현과 테스트를 통해 구현의 한계를 확인합니다.'),
              ('개발 초기부터 보안', '위협 모델링, 민감정보 보호, 비밀값 검사를 고려합니다.<br>Git Hook과 CI를 활용해 반복적인 검사를 자동화합니다.'),
              ('AI 활용과 검증 책임', 'Claude Code · ChatGPT · Agent Skills를 개발 과정에 활용합니다.<br>개발 하네스를 구성하고 AI의 결과는 문서·코드·테스트로 검증합니다.')]
pr_html = ''.join('<li><span class="n mono">%02d</span><span class="h">%s</span><span class="d">%s</span></li>' % (i + 1, h, d) for i, (h, d) in enumerate(principles))

focus = [('데이터 정합성', '동시성 제어 · 트랜잭션 · 중복 처리 방지'), ('분산 시스템', 'MSA 전환 · 서비스 간 통신 · 장애 대응'),
         ('애플리케이션 보안', '분산 인증 · 접근 제어 · 민감정보 보호'), ('개발 품질 및 자동화', '테스트 · CI/CD · 보안 검증 하네스')]
focus_html = ''.join('<li><span class="n mono">%02d</span><div><div class="h">%s</div><div class="d">%s</div></div></li>' % (i + 1, h, d) for i, (h, d) in enumerate(focus))

contacts = [('Email', 'mailto:eehiuh@gmail.com', 'eehiuh@gmail.com'), ('GitHub', GH, 'github.com/rlaksl'),
            ('Technical Wiki', WIKI, '기술 구현 및 설계 기록'), ('PDF Portfolio', 'assets/portfolio.pdf', '전체 포트폴리오 PDF')]
contact_html = ''.join('<li><a href="%s"><span class="k">%s</span><span class="v">%s</span><span class="go">↗</span></a></li>' % (h, k, v) for k, h, v in contacts)

page = f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>김환희 · Backend Developer</title>
<link rel="icon" type="image/svg+xml" href="assets/favicon.svg">
<meta name="description" content="데이터 정합성과 보안, 인증을 고민하는 백엔드 개발자 김환희의 포트폴리오">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700&family=Red+Hat+Mono:wght@500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css?v=22">
</head>
<body class="v-bold">
<nav class="nav"><div class="wrap">
  <a class="logo" href="#top"><span class="bar" aria-hidden="true"></span>김환희<span class="role">Backend Developer</span></a>
  <ul>
    <li><a href="#about"><span class="no mono">01</span>About</a></li>
    <li><a href="#projects"><span class="no mono">02</span>Projects</a></li>
    <li><a href="#notes"><span class="no mono">03</span>Notes</a></li>
    <li><a href="#principles"><span class="no mono">04</span>Principles</a></li>
    <li><a href="#contact"><span class="no mono">05</span>Contact</a></li>
  </ul>
</div></nav>

<header class="hero" id="top"><div class="wrap">
  <div class="eyebrow mono">BACKEND DEVELOPER</div>
  <h1><span class="ln">설계하고</span><span class="ln">의심하고</span><span class="ln"><em>증명</em>합니다.</span></h1>
  <p class="lead hero-in">기술 선택에는 근거를, 구현에는 검증을.<br>시스템의 안정성과 신뢰성을 고민하는 백엔드 개발자 김환희입니다.</p>
  <div class="links hero-in">
    <a class="btn" href="{GH}">GitHub</a>
    <a class="btn" href="{WIKI}">Technical Wiki</a>
    <a class="btn" href="mailto:eehiuh@gmail.com">Email</a>
    <a class="btn btn-pdf" href="assets/portfolio.pdf" target="_blank" rel="noopener">PDF 포트폴리오 ↓</a>
  </div>
  <div class="metrics hero-in">
    <div class="metric"><div class="num"><span class="count" data-to="19000">19,000</span><small>건</small></div><div class="t">동일 좌석 요청 검증</div><div class="s">임시 점유 성공 1건 · 중복 점유 0건</div><a class="ev" href="#ticket">티켓 예매에서 보기 ↓</a></div>
    <div class="metric"><div class="num"><span class="count" data-to="6">6</span><small>개</small></div><div class="t">마이크로서비스 구조 전환 참여</div><div class="s">서비스 분리 및 분산 인증</div><a class="ev" href="#replant">REPLANT에서 보기 ↓</a></div>
    <div class="metric"><div class="num"><span class="count" data-to="3">3</span><small>단계</small></div><div class="t">개발 보안 검증 체계</div><div class="s">로컬 검사 · CI · 병합 통제</div><a class="ev" href="#sandbox">샌드박스에서 보기 ↓</a></div>
  </div>
</div></header>

<section class="tint" id="about"><div class="wrap">
  <div class="section-no mono">01 — ABOUT</div>
  <h2>About</h2>
  <div class="about">
    <div>
      <p class="intro">서비스가 나뉘고 요청이 몰려도 데이터가 틀어지지 않는 시스템을 만들고 싶습니다. 기능이 동작하는 것에서 멈추지 않고, 실패하는 경로를 먼저 찾아 재현하고 그 결과를 기록합니다.</p>
      <dl class="kv">
        <dt>Stack</dt><dd>Java · Spring Boot · PostgreSQL · Redis</dd>
        <dt>GitHub</dt><dd><a href="{GH}">github.com/rlaksl</a></dd>
        <dt>Email</dt><dd><a href="mailto:eehiuh@gmail.com">eehiuh@gmail.com</a></dd>
      </dl>
    </div>
    <ul class="focus">{focus_html}</ul>
  </div>
  <div class="other">
    <h3>교육</h3>
    <ul>{edu_html}</ul>
  </div>
</div></section>

<section id="projects"><div class="wrap">
  <div class="section-no mono">02 — PROJECTS</div>
  <h2>Projects</h2>
  <div class="cards">{replant}{ticket}{sandbox}{studyo}</div>
  <div class="other">
    <h3>이전 프로젝트</h3>
    <ul>{other_html}</ul>
  </div>
</div></section>

<section class="tint" id="notes"><div class="wrap">
  <div class="section-no mono">03 — NOTES</div>
  <h2>Notes</h2>
  <ul class="notes">{notes_html}</ul>
</div></section>

<section id="principles"><div class="wrap">
  <div class="section-no mono">04 — PRINCIPLES</div>
  <h2>Principles</h2>
  <ul class="principles">{pr_html}</ul>
</div></section>

<section class="tint" id="contact"><div class="wrap">
  <div class="section-no mono">05 — CONTACT</div>
  <h2>Contact</h2>
  <div class="contact">
    <div>
      <p class="name">김환희</p>
      <p class="role">Backend Developer</p>
      <div class="line"></div>
      <p class="msg">기술적 판단의 근거를 남기고,<br>검증 가능한 결과를 만듭니다.</p>
    </div>
    <ul class="clist">{contact_html}</ul>
  </div>
</div></section>

<footer><div class="wrap"><span>© 2026 김환희 · Backend Developer</span><span>최종 수정 2026.11 · <a href="#top">↑ Top</a></span></div></footer>
<dialog class="modal" id="modal" aria-label="자료 보기">
  <div class="modal-head"><strong id="modal-title"></strong><span><a id="modal-open" href="#" target="_blank" rel="noopener">새 탭에서 열기 ↗</a><button type="button" class="modal-close" aria-label="닫기">✕</button></span></div>
  <div class="modal-body"><iframe id="modal-frame" title="자료" allow="autoplay; fullscreen; encrypted-media" allowfullscreen></iframe></div>
</dialog>
<script src="main.js?v=10" defer></script>
</body>
</html>
'''
open(OUT, 'w', encoding='utf-8', newline='\n').write(page)
print('ok', len(page))
