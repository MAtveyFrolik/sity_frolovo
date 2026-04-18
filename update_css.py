with open('style.css', 'a', encoding='utf-8') as f:
    f.write('''

/* Mobile Menu Styles */
.mobile-menu-overlay {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background: #fff;
  z-index: 1000;
  display: flex;
  flex-direction: column;
  transform: translateX(100%);
  transition: transform 0.3s ease-in-out;
}
.mobile-menu-overlay.active {
  transform: translateX(0);
}
.mobile-menu-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 16px;
  height: 64px;
  border-bottom: 1px solid var(--border-color);
  background: #fff;
}
.mobile-nav {
  display: flex;
  flex-direction: column;
  padding: 24px 16px;
  gap: 24px;
  overflow-y: auto;
}
.mobile-nav a {
  text-decoration: none;
  font-size: 18px;
  font-weight: 500;
  color: var(--text-dark);
}
.mobile-nav a.active {
  color: var(--primary);
}
''')

with open('main.css', 'a', encoding='utf-8') as f:
    f.write('''
@media (max-width: 1024px) {
  /* Fix tablet events and attractions scroll */
  .events-grid, .attr-grid {
    display: flex !important;
    flex-wrap: nowrap !important;
    overflow-x: auto !important;
    scroll-snap-type: x mandatory !important;
    gap: 16px !important;
    padding-bottom: 24px !important;
  }
  .event-card, .attr-main, .attr-subgrid {
    min-width: 320px !important;
    scroll-snap-align: start !important;
    flex-shrink: 0 !important;
  }
  
  /* Hide news list on tablet */
  .news-list {
    display: none !important;
  }
  .news-stats {
    margin-top: 0 !important;
  }
}

@media (max-width: 768px) {
  /* Fix mobile layout */
  .about-image {
    display: none !important;
  }
  .events-grid, .attr-grid {
    flex-direction: column !important;
    overflow-x: visible !important;
  }
  .event-card, .attr-main, .attr-subgrid {
    min-width: 100% !important;
  }
  
  /* Show news list again on mobile */
  .news-list {
    display: flex !important;
    flex-direction: column !important;
  }
}
''')

print('Updated CSS.')
