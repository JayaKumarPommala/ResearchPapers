"""Validate the static atlas in Chromium. Set CHROMIUM to a custom executable if needed."""
import os
import re
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent
url = (ROOT / 'index.html').as_uri()
errors = []
with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=os.getenv("CHROMIUM"),
                                args=['--disable-gpu','--no-zygote','--disable-software-rasterizer'])
    page=browser.new_page()
    page.set_default_timeout(4000)
    page.on('pageerror',lambda err:errors.append(str(err)))
    page.on('request',lambda r:errors.append(r.url) if r.url.startswith('http') else None)
    page.goto(url)
    page.wait_for_selector('body.ready')
    ids=page.locator('[id]').evaluate_all('es => es.map(e=>e.id)')
    assert len(ids)==len(set(ids))
    anchors=page.locator('a[href^="#"]').evaluate_all('es=>es.map(e=>e.hash.slice(1))')
    assert not set(anchors)-set(ids)
    pages=page.locator('.page').evaluate_all('es=>es.map(e=>e.id)')
    assert len(pages)==21
    assert "Yoga Vāsiṣṭha" not in page.locator('body').inner_text()
    assert "Multiverse, Gender and Multiple Creations" in page.title()
    assert page.locator('.paths a').evaluate_all("as=>as.map(a=>a.hash)") == ['#worlds','#gender','#creations']
    assert page.locator('#sanskrit blockquote[lang=sa]').count()==12
    for destination in ['#worlds','#gender','#creations']:
        page.click('.paths a[href="'+destination+'"]')
        page.wait_for_selector(destination+':visible')
        page.go_back()
        page.wait_for_selector('#overview:visible')
    for term,name in [('Bhangashwana','gender'),('kalpa','creations'),('Kakudmi','journeys'),('Koovagam','aravan'),('multiverse','worlds')]:
        page.fill('#search',term)
        page.press('#search','Enter')
        page.wait_for_selector('#'+name+':visible')
    for key, n in [('chapter-2-3',36),('chapter-6-1-22',53)]:
        rows=page.locator(f'#{key} tbody tr td:first-child').all_text_contents()
        coverage=set()
        for row in rows:
            vals=list(map(int,re.findall(r'\d+',row)))
            coverage.update(range(vals[0],vals[-1]+1))
        assert coverage==set(range(1,n+1))
    page.evaluate("location.hash='corpus'")
    page.wait_for_selector('#corpus:visible')
    assert page.locator('#corpus .record:visible').count()==60
    assert page.locator('#corpus .work:visible').count()==22
    assert page.locator('#corpus .record blockquote[lang=sa]').count()==60
    assert page.locator('#commentaries blockquote[lang=sa]').count()==3
    assert not re.search('Sāyaṇa|Śaṅkara|BhGS_',page.locator('#corpus').inner_text())
    for choice,count in [('M',22),('G',21),('C',17)]:
        page.select_option('#topic-select',choice)
        assert page.locator('.record:visible').count()==count
    page.select_option('#work-select','fv')
    assert page.locator('.record:visible').count()==1
    page.select_option('#topic-select','M')
    assert page.locator('.record:visible').count()==2
    page.fill('#passage-query','रोमकूपेषु')
    assert page.locator('.record:visible').count()==2
    page.fill('#passage-query','unmatched')
    assert 'No passages match' in page.locator('#matches').inner_text()
    page.click('#clear-passages')
    page.fill('#passage-query','Arjuni')
    assert page.locator('.record:visible').count()==1
    page.evaluate("location.hash='text-mb-7'")
    page.wait_for_selector('#text-mb-7:visible:target')
    assert 'सप्तमं जन्म' in page.locator('#text-mb-7').inner_text()
    page.click('#text-mb-7 .compare a[href="#text-ag-2"]')
    page.wait_for_selector('#text-ag-2:target:visible')
    page.go_back()
    page.wait_for_selector('#text-mb-7:target:visible')
    page.reload()
    page.wait_for_selector('#text-mb-7:visible:target')

    page.click('#text-mb-7 .full-link')
    page.wait_for_selector('#read-mb-7[open]:target:visible')
    assert page.locator('#read-mb-7 p[lang=sa]').count()==19
    assert page.locator('#fulltext p[lang=sa]').count()==6570
    assert page.locator('[data-part=study] p[lang=sa]').count()==4338
    assert page.locator('[data-part=match] p[lang=sa]').count()==2232
    assert page.locator('.record .full-link').count()==60
    assert page.locator('#read-mb-bhanga p[lang=sa]').count()==49
    assert page.locator('#read-mb-war p[lang=sa]').count()==43
    assert page.locator('#read-sk-mothers p[lang=sa]').count()==41
    assert page.locator('#fulltext .volume').count()==22
    assert page.locator('#read-pa-3 p[lang=sa]').count()==204
    assert 'अण्डजं चापि' in page.locator('#read-mb-7').inner_text()
    page.fill('#verse-search','12.335.39')
    assert page.locator('.reading-set:visible').count()==1
    assert 'सप्तमं जन्म' in page.locator('.verse-match').inner_text()
    page.fill('#verse-search','')
    page.select_option('#book-select','rm')
    assert page.locator('.reading-set:visible').count()==9
    page.click('#expand-verse')
    assert page.locator('#fulltext p[lang=sa]:visible').count()==170
    page.click('#fold-verse')
    page.click('#reset-verse')
    page.select_option('#set-select','match')
    assert page.locator('.reading-set:visible').count()==349
    page.evaluate('location.hash="read-pa-3"')
    page.wait_for_selector('#read-pa-3[open]:target:visible')
    page.fill('#verse-search','पुनरर्जुनतां')
    assert page.locator('#read-pa-3 .verse-match').count()==1
    page.click('#reset-verse')
    page.click('#fold-verse')
    for term, key, n in [
            ('74.145','pa-3',1), ('5.74.145','pa-3',1), ('५.७४.१४५','pa-3',1),
            ('3.3.9.54','sk-ws68615',1), ('Brahmottara 9.54','sk-ws68615',1),
            ('2.33','ku-ws46779',2), ('2.33ख','ku-ws46779',1),
            ('10.27','va-ws125816',1), ('10.28','va-ws125816',1),
            ('6.33.13','mb-gita-form',1), ('7.94.7','rm-lotus',1)]:
        page.fill('#verse-search',term)
        assert page.locator(f'#read-{key} .verse-match').count()==n, (term,key)
    page.fill('#verse-search','शिखण्डी')
    page.click('#fold-verse')
    selected = page.locator('.reading-set:visible').count()
    assert selected > 0
    page.evaluate("""() => {
        window.print = () => {
            window.dispatchEvent(new Event('beforeprint'))
            window.printed = document.querySelectorAll('.reading-set[open]:not([hidden])').length
            window.dispatchEvent(new Event('afterprint'))
        }
    }""")
    for button in ('#print-verse','#print'):
        page.click(button)
        assert page.evaluate('window.printed')==selected
        assert page.locator('.reading-set[open]').count()==0
    page.fill('#verse-search','nonsense-no-result')
    assert page.locator('#print-verse').is_disabled()
    page.click('#reset-verse')
    page.evaluate("location.hash='audit'")
    page.wait_for_selector('#audit:visible')
    assert page.locator('#audit li a[href^="#read-"]').count()>=32
    page.click('#audit a[href="#read-sk-ws68615"]')
    page.wait_for_selector('#read-sk-ws68615[open]:visible')
    assert page.locator('#read-sk-ws68615 p[lang=sa]').count()==93
    page.click('#fold-verse')
    for width in [320,390,768,1024,1440]:
        page.set_viewport_size({'width':width,'height':820})
        for name in pages:
            page.evaluate('s => location.hash=s',name)
            page.wait_for_selector('#'+name+':visible')
            assert page.locator('.page:visible').count()==1
            assert page.locator('.links [aria-current=page]').get_attribute('href')=='#'+name
            assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1'), (width,name)
            assert page.evaluate('document.querySelector(".page:not([hidden])").getBoundingClientRect().top >= document.querySelector(".top").getBoundingClientRect().bottom-1'),(width,name)
    page.locator('#search').fill('counts')
    page.locator('#search').press('Enter')
    page.wait_for_selector('#counts:visible')
    page.select_option('#counts select','Texts')
    assert page.locator('#counts tbody tr:visible').count()==2
    page.fill('#counts input','Bharata')
    assert page.locator('#counts tbody tr:visible').count()==1
    page.click('#counts tbody tr:visible a')
    page.wait_for_selector('#yv-6-1-22-26:target:visible')
    assert page.locator('tr:target').count()==1
    assert page.evaluate('document.querySelector("tr:target").getBoundingClientRect().top>50')
    page.reload()
    page.wait_for_selector("tr:target")
    assert page.evaluate('document.querySelector("tr:target").getBoundingClientRect().top>50')
    page.fill('#chapter-6-1-22 input' ,'nonexistentstring')
    assert page.locator('#chapter-6-1-22 tbody tr:visible').count()==0
    page.click('#chapter-6-1-22 .filters button')
    assert page.locator('#chapter-6-1-22 tbody tr:visible').count()==22
    page.click('#toggle')
    assert not page.locator('.rail').is_visible()
    page.click('#toggle')
    page.set_viewport_size({'width':390,'height':820})
    page.click('#mobile')
    page.fill('#search','gender')
    page.click('.links a[href="#gender"]')
    page.wait_for_selector('#gender:visible')
    assert not page.locator('#nav').is_visible()
    page.emulate_media(media='print')
    assert not page.locator('.top').is_visible()
    assert page.locator('.page:visible').count()==1
    assert len(page.pdf(format="A4"))>5000
    assert not errors,errors
    plain=browser.new_page(java_script_enabled=False)
    plain.goto(url)
    assert plain.locator('.page:visible').count()==21
    assert plain.locator('tbody tr').count()==63
    browser.close()
    print(f'Passed 21 sections, 6,570 full units, 60 passages across 22 texts at 5 viewport widths, 89 verses, {len(anchors)} links, filters, mobile menu, print and script-free reading.')
