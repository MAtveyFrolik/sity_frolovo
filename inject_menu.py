import glob
import os

menu_html = '''
  <!-- Mobile Menu Overlay -->
  <div class="mobile-menu-overlay">
    <div class="mobile-menu-header">
      <a href="/" class="logo">
        <svg width="32" height="32" viewBox="0 0 32 32" fill="none" xmlns="http://www.w3.org/2000/svg">
          <path d="M16 2L2 9L16 16L30 9L16 2Z" fill="#F2C94C"/>
          <path d="M2 23L16 30L30 23V9L16 16L2 9V23Z" fill="#0F3B6C"/>
        </svg>
        ФРОЛОВО
      </a>
      <button class="icon-btn mobile-menu-close">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/></svg>
      </button>
    </div>
    <nav class="mobile-nav">
      <a href="/" class="active">О городе</a>
      <a href="/events.html">События</a>
      <a href="/attractions.html">Достопримечательности</a>
      <a href="/enterprises.html">Предприятия</a>
      <a href="/documents.html">Документы</a>
      <a href="#">Информация</a>
      <a href="#">Обратная связь</a>
      <a href="/profile.html">Личный кабинет</a>
    </nav>
  </div>
'''

script_tag = '<script type="module" src="/main.js"></script>\n</body>'

for file in glob.glob('*.html'):
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    if 'mobile-menu-overlay' not in content:
        content = content.replace('</body>', menu_html + script_tag)
        
        with open(file, 'w', encoding='utf-8') as f:
            f.write(content)

print('Injected menu to HTML files.')
