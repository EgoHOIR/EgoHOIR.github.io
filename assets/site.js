/* Shared site chrome for the EgoHOIR benchmark portal.
   Pages include this file, then call EgoHOIR.chrome.mount({active:'...'})
   which fills <header id="site-header"></header> and <footer id="site-footer"></footer>.
   Navigation, footer, and the language switcher are maintained here only.
   All links are relative so the site works under any GitHub Pages subpath. */
'use strict';
window.EgoHOIR = window.EgoHOIR || {};
(function () {
  const NAV_ITEMS = [
    { href: 'index.html', key: 'home', en: 'Home', zh: '首页' },
    { href: 'benchmark.html', key: 'benchmark', en: 'Benchmark', zh: '基准' },
    { href: 'leaderboard.html', key: 'leaderboard', en: 'Leaderboard', zh: '排行榜' },
    { href: 'submit.html', key: 'submit', en: 'Submit', zh: '提交' }
  ];
  const chromeCSS =
    'body>header{position:sticky;top:0;z-index:50;height:82px;display:flex;align-items:center;justify-content:space-between;gap:20px;padding:0 max(4%,calc((100vw - 1290px)/2));background:rgba(255,255,255,.92);backdrop-filter:blur(20px);border-bottom:1px solid #f1f1f1}' +
    'body>header .brand{font-size:20px;font-weight:700;letter-spacing:-.045em;white-space:nowrap}' +
    'body>header .brand a{color:inherit}' +
    'body>header nav{display:flex;align-items:center;gap:22px;margin-left:auto;margin-right:16px;font-size:15px;white-space:nowrap}' +
    'body>header nav a{color:#2f3237}body>header nav a:hover{color:#202124}body>header nav a.active{color:#202124;font-weight:700}' +
    '.lang{display:inline-flex;padding:4px;gap:4px;border:1px solid #e3e5e8;border-radius:99px;background:#fff}' +
    '.lang button{border:0;border-radius:99px;padding:7px 11px;font-size:12px;font-weight:700;background:transparent;color:#43464b;cursor:pointer}' +
    '.lang button.active{background:#202124;color:#fff}' +
    '.header-tools{display:flex;align-items:center;gap:8px}' +
    '.theme-toggle{width:36px;height:36px;border:1px solid #e3e5e8;border-radius:99px;background:#fff;color:#43464b;font-size:15px;line-height:1;display:inline-flex;align-items:center;justify-content:center;cursor:pointer}' +
    'footer.site-footer{width:min(100%,calc(100vw - 48px));max-width:var(--page,1200px);margin:30px auto 0;padding:16px 20px;border:1px solid #dfe5ec;border-radius:12px;color:#3e444d;font-size:13px;display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap}' +
    'footer.site-footer nav{display:flex;gap:14px;flex-wrap:wrap}' +
    'footer.site-footer a{text-decoration:none}footer.site-footer a:hover{text-decoration:underline}' +
    'html[data-theme="dark"] body>header{background:rgba(15,17,21,.92);border-bottom-color:#24272d}' +
    'html[data-theme="dark"] body>header nav a{color:#d6dade}html[data-theme="dark"] body>header nav a:hover,html[data-theme="dark"] body>header nav a.active{color:#e6e7ea}' +
    'html[data-theme="dark"] .lang{background:#181b20;border-color:#2f333a}' +
    'html[data-theme="dark"] .lang button{color:#d6dade}html[data-theme="dark"] .lang button.active{background:#3a3f47;color:#fff}' +
    'html[data-theme="dark"] .theme-toggle{background:#181b20;border-color:#2f333a;color:#dfe3e8}' +
    'html[data-theme="dark"] footer.site-footer{border-color:#2f333a;color:#c3c8d0}' +
    '@media(max-width:1080px){body>header{height:auto;padding-top:10px;padding-bottom:10px}body>header nav{gap:12px;font-size:13px;flex-wrap:wrap}}' +
    '@media(max-width:620px){.header-tools{position:absolute;right:10px;top:10px}.header-tools .lang{position:static}}';

  const styleEl = document.createElement('style');
  styleEl.textContent = chromeCSS;

  const chrome = {
    mount(opts) {
      opts = opts || {};
      document.head.appendChild(styleEl);
      const header = document.getElementById('site-header');
      if (header) {
        const active = opts.active || '';
        header.innerHTML =
          '<div class="brand"><a href="index.html">EgoHOIR</a></div>' +
          '<nav aria-label="Main navigation" data-i18n-aria data-en-aria="Main navigation" data-zh-aria="主导航">' +
          NAV_ITEMS.map(item =>
            `<a href="${item.href}"${item.key === active ? ' class="active"' : ''} data-i18n data-en="${item.en}" data-zh="${item.zh}">${item.en}</a>`
          ).join('') +
          '</nav>' +
          '<div class="header-tools"><div class="lang" role="group" aria-label="Language" data-i18n-aria data-en-aria="Language" data-zh-aria="语言"><button data-lang="en">EN</button><button data-lang="zh">ZH</button></div>' +
          '<button type="button" class="theme-toggle" aria-label="Toggle dark mode">☾</button></div>';
      }
      const footer = document.getElementById('site-footer');
      if (footer) footer.remove();
      document.querySelectorAll('.lang button').forEach(b => {
        b.onclick = () => window.EgoHOIR.i18n.apply(b.dataset.lang);
      });
      const toggle = document.querySelector('.theme-toggle');
      const syncToggle = () => {
        const dark = document.documentElement.getAttribute('data-theme') === 'dark';
        const zh = window.EgoHOIR.i18n.current === 'zh';
        if (toggle) { toggle.textContent = dark ? '☀' : '☾'; toggle.setAttribute('aria-label', dark ? (zh ? '切换到浅色模式' : 'Switch to light mode') : (zh ? '切换到深色模式' : 'Switch to dark mode')); }
      };
      syncToggle();
      document.addEventListener('egohoir:lang', syncToggle);   // the label follows the language
      if (toggle) toggle.onclick = () => {
        const dark = document.documentElement.getAttribute('data-theme') !== 'dark';
        document.documentElement.setAttribute('data-theme', dark ? 'dark' : 'light');
        try { localStorage.setItem('egohoir_theme', dark ? 'dark' : 'light'); } catch (e) {}
        syncToggle();
        document.dispatchEvent(new CustomEvent('egohoir:theme', { detail: { theme: dark ? 'dark' : 'light' } }));
      };
      window.addEventListener('storage', e => {
        if (e.key === 'egohoir_theme') {
          document.documentElement.setAttribute('data-theme', e.newValue === 'dark' ? 'dark' : 'light');
          syncToggle();
        }
      });
    }
  };

  const i18n = {
    current: 'en',
    resolve(preferred) {
      if (preferred === 'en' || preferred === 'zh') return preferred;
      const q = new URLSearchParams(location.search).get('lang');
      if (q === 'en' || q === 'zh') return q;
      const saved = localStorage.getItem('hot3d_home_lang');
      if (saved === 'en' || saved === 'zh') return saved;
      return 'en';
    },
    apply(lang) {
      i18n.current = i18n.resolve(lang);
      document.documentElement.lang = i18n.current === 'zh' ? 'zh-CN' : 'en';
      document.querySelectorAll('[data-i18n]').forEach(el => {
        const en = el.dataset.en || el.innerHTML;
        const zh = el.dataset.zh || en;
        el.innerHTML = i18n.current === 'zh' ? zh : en;
      });
      // accessible names follow the language the same way: data-i18n-aria with data-en-aria / data-zh-aria
      const zhNow = i18n.current === 'zh';
      document.querySelectorAll('[data-i18n-aria]').forEach(el => {
        const text = zhNow ? el.dataset.zhAria : el.dataset.enAria;
        if (text) el.setAttribute('aria-label', text);
      });
      document.querySelectorAll('.lang button').forEach(b =>
        b.classList.toggle('active', b.dataset.lang === i18n.current));
      localStorage.setItem('hot3d_home_lang', i18n.current);
      document.dispatchEvent(new CustomEvent('egohoir:lang', { detail: { lang: i18n.current } }));
    },
    init() { i18n.apply(); }
  };

  window.EgoHOIR.chrome = chrome;
  window.EgoHOIR.i18n = i18n;

  /* Track/release status text — the single user-facing copy of submission
     state, derived only from benchmark_registry fields (tier, release_status,
     submission_enabled, submission_mode). Supported release_status values:
       preview            official track defined; submissions not yet open
       open               submissions accepted via submission_mode
       temporarily_closed previously open, paused
       paper-reported only / unsupported   no submission entry
     Pages re-render on the `egohoir:lang` event; no page keeps its own copy. */
  const status = {
    _t(lang, en, zh) { return lang === 'zh' ? zh : en; },
    _isOpen(entry) {
      return !!(entry && entry.tier === 'official' &&
                entry.release_status === 'open' && entry.submission_enabled);
    },
    release(entry, lang) {
      const L = lang || 'en';
      if (!entry) return '—';
      if (entry.tier !== 'official' || entry.release_status === 'unsupported')
        return this._t(L, 'results only', '仅展示结果');
      if (entry.release_status === 'open') return this._t(L, 'open', '已开放');
      if (entry.release_status === 'temporarily_closed' || entry.release_status === 'temporarily-closed')
        return this._t(L, 'temporarily closed', '暂停接收');
      return this._t(L, 'opening soon', '即将开放');
    },
    submission(entry, lang) {
      const L = lang || 'en';
      if (!entry || entry.tier !== 'official' || entry.release_status === 'unsupported')
        return this._t(L, 'not open', '不开放');
      const mode = entry.submission_mode === 'manual' ? this._t(L, 'manual review', '人工评审') : (entry.submission_mode || 'manual');
      if (this._isOpen(entry))
        return this._t(L, 'open · ' + mode, '已开放 · ' + mode);
      if (entry.release_status === 'temporarily_closed' || entry.release_status === 'temporarily-closed')
        return this._t(L, 'temporarily closed', '暂停接收');
      return this._t(L, 'opening soon · ' + mode, '即将开放 · ' + mode);
    },
    banner(entry, lang) {
      const L = lang || 'en';
      const paused = entry && (entry.release_status === 'temporarily_closed' || entry.release_status === 'temporarily-closed');
      if (!entry || entry.tier !== 'official' || entry.release_status === 'unsupported')
        return {
          title: this._t(L, 'This setup has no official submission entry.', '该设置无正式提交入口。'),
          detail: this._t(L, 'Diagnostic and exploratory results are display-only.', '诊断与探索结果仅作展示。')
        };
      if (status._isOpen(entry))
        return {
          title: this._t(L, 'Evaluation requests are open.', '评测申请已开放。'),
          detail: this._t(L, 'Submissions follow the manual review process below.', '按下方人工评审流程提交。')
        };
      if (paused)
        return {
          title: this._t(L, 'This track is temporarily not accepting submissions.', '该赛道暂停接收提交。'),
          detail: this._t(L, 'Reopening will be announced here.', '重新开放时间将在此公布。')
        };
      return {
        title: this._t(L, 'Official benchmark — evaluation requests opening soon.', '正式基准——评测申请即将开放。'),
        detail: this._t(L, 'Submissions are not being accepted yet.', '尚未开始接收提交。')
      };
    }
  };
  window.EgoHOIR.status = status;
})();
