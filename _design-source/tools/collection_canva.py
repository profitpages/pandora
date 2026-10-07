"""Collection page to the Canva layout: toolbar (pieces · sort by · filter), pagination numbers above LOAD MORE,
desktop filter toggle for the sidebar."""
import os, json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))

p = 'sections/main-collection.liquid'
t = open(p, encoding='utf-8').read()
rep = [
    ('''<p class="coll__bar-count" role="status">{{ 'collections.product_count' | t: count: collection.products_count }}</p>''',
     '''<p class="coll__bar-count" role="status">{{ 'collections.pieces' | t: count: collection.products_count }}</p>'''),
    ('''                <label class="visually-hidden" for="SortBy-{{ section.id }}">{{ 'collections.sort_by' | t }}</label>''',
     '''                <label class="coll__sort-label" for="SortBy-{{ section.id }}">{{ 'collections.sort_by' | t }}</label>'''),
    ('''{%- render 'pagination', paginate: paginate, anchor: '#ProductGrid', load_more: s.load_more, show_progress: true -%}''',
     '''{%- render 'pagination', paginate: paginate, anchor: '#ProductGrid', load_more: s.load_more, show_progress: false -%}'''),
]
for a, b in rep:
    assert a in t, a[:60]
    t = t.replace(a, b, 1)
# The Filter button sits after Sort, as in Canva: move the filter button block after the sort block
fa = t.index("              {%- if show_filters -%}\n                <button class=\"coll__filter-btn\"")
fb = t.index("              {%- endif -%}\n", fa) + len("              {%- endif -%}\n")
filt = t[fa:fb]
t = t[:fa] + t[fb:]
sa = t.index("              {%- if s.enable_sorting -%}")
sb = t.index("              {%- endif -%}\n", sa) + len("              {%- endif -%}\n")
t = t[:sb] + filt + t[sb:]
t = t.replace("<span>{{ 'collections.filter_sort' | t }}</span></button>", "<span>{{ 'collections.filter_sort' | t }}</span></button>", 1)
open(p, 'w', encoding='utf-8', newline='\n').write(t)

# Pagination: in load-more mode, page numbers (01 02 03) above a dark LOAD MORE button
p = 'snippets/pagination.liquid'
t = open(p, encoding='utf-8').read()
start = t.index('{%- if paginate.pages > 1 -%}')
t = t[:start] + '''{%- if paginate.pages > 1 -%}
  <nav class="pagination{% if load_more %} pagination--more{% endif %}" aria-label="{{ 'general.pagination' | t }}">
    {%- if show_progress -%}
      {%- assign shown = paginate.current_page | times: paginate.page_size | at_most: paginate.items -%}
      <p class="pagination__note">{{ 'collections.showing_x_of_y' | t: shown: shown, total: paginate.items }}</p>
    {%- endif -%}
    <ul class="pagination__list" role="list">
      {%- if paginate.previous and load_more != true -%}
        <li><a class="pagination__item" href="{{ paginate.previous.url }}{{ anchor }}" aria-label="{{ 'general.previous' | t }}">{% render 'icon', name: 'chevron-left', size: 18 %}</a></li>
      {%- endif -%}
      {%- for part in paginate.parts -%}
        {%- capture num -%}{% if load_more and part.title.size == 1 %}0{% endif %}{{ part.title }}{%- endcapture -%}
        <li>
          {%- if part.is_link -%}
            <a class="pagination__item" href="{{ part.url }}{{ anchor }}" aria-label="{{ 'general.page' | t: page: part.title }}">{{ num }}</a>
          {%- elsif part.title == paginate.current_page -%}
            <span class="pagination__item is-current" aria-current="page">{{ num }}</span>
          {%- else -%}
            <span class="pagination__item pagination__item--gap">{{ part.title }}</span>
          {%- endif -%}
        </li>
      {%- endfor -%}
      {%- if paginate.next and load_more != true -%}
        <li><a class="pagination__item" href="{{ paginate.next.url }}{{ anchor }}" aria-label="{{ 'general.next' | t }}">{% render 'icon', name: 'chevron-right', size: 18 %}</a></li>
      {%- endif -%}
    </ul>
    {%- if load_more and paginate.next -%}
      <a class="btn pagination__more" href="{{ paginate.next.url }}{{ anchor }}" data-load-more>{{ 'collections.load_more' | t }}</a>
    {%- endif -%}
  </nav>
{%- endif -%}
'''
open(p, 'w', encoding='utf-8', newline='\n').write(t)

# Filter button: on desktop with the sidebar layout it collapses / restores the sidebar
p = 'assets/theme.js'
t = open(p, encoding='utf-8').read()
old = "      this.toggle?.addEventListener('click', () => this.set(true));\n"
new = """      this.toggle?.addEventListener('click', () => {
        if (this.classList.contains('coll--sidebar') && matchMedia('(min-width: 990px)').matches) {
          const collapsed = this.classList.toggle('is-collapsed');
          this.toggle.setAttribute('aria-expanded', String(!collapsed));
        } else this.set(true);
      });
"""
assert old in t
t = t.replace(old, new, 1)
open(p, 'w', encoding='utf-8', newline='\n').write(t)

L = json.load(open('locales/en.default.json', encoding='utf-8'))
print(L['collections'].get('pieces'), L['collections'].get('refine'), L['collections'].get('load_more'))
L['collections']['refine'] = 'Refine'
L['collections']['apply'] = 'Apply'
L['collections']['clear'] = 'Clear all'
json.dump(L, open('locales/en.default.json', 'w', encoding='utf-8', newline='\n'), indent=2, ensure_ascii=False)
print('ok')
