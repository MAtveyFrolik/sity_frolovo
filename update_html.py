import glob

header_old = '    <nav class="main-nav">'
header_new = '''    <button class="icon-btn mobile-menu-btn mobile-only flex" style="display: none;">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="3" y1="12" x2="21" y2="12"/><line x1="3" y1="6" x2="21" y2="6"/><line x1="3" y1="18" x2="21" y2="18"/></svg>
    </button>
    <nav class="main-nav">'''

hero_old = '''    <div class="hero-content">
      <h1>Администрация</h1>
      <div class="hero-actions">
        <a href="#" class="btn">Изучить услуги <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 12h14M12 5l7 7-7 7"/></svg></a>
        <button class="btn-secondary">
          <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polygon points="11 5 6 9 2 9 2 15 6 15 11 19 11 5"/><path d="M19.07 4.93a10 10 0 0 1 0 14.14M15.54 8.46a5 5 0 0 1 0 7.07"/></svg>
        </button>
      </div>
    </div>'''

hero_new = '''    <div class="hero-content">
      <h1 class="desktop-only">Администрация</h1>
      <h1 class="mobile-only" style="display:none; font-size: 32px;">Добро пожалуй<br>в Фролово</h1>
      <div class="hero-actions desktop-only">
        <a href="#" class="btn">Изучить услуги <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 12h14M12 5l7 7-7 7"/></svg></a>
        <button class="btn-secondary">
          <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polygon points="11 5 6 9 2 9 2 15 6 15 11 19 11 5"/><path d="M19.07 4.93a10 10 0 0 1 0 14.14M15.54 8.46a5 5 0 0 1 0 7.07"/></svg>
        </button>
      </div>
      <div class="hero-actions mobile-only flex" style="display:none; justify-content: center;">
        <button class="btn-secondary" style="background: rgba(255,255,255,0.3); width: 64px; height: 64px; border-radius: 50%;">
          <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polygon points="5 3 19 12 5 21 5 3"/></svg>
        </button>
      </div>
    </div>'''

for file in glob.glob('*.html'):
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    content = content.replace(header_old, header_new)
    if 'hero-content' in content:
        content = content.replace(hero_old, hero_new)
        
    with open(file, 'w', encoding='utf-8') as f:
        f.write(content)

print('Updated HTML files.')
