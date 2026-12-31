#!/usr/bin/python3
import runpy, os, tempfile, json
from datetime import date, timedelta
from pathlib import Path
from unittest.mock import patch

with tempfile.TemporaryDirectory() as work:
    os.environ['XDG_DATA_HOME']=work
    q=runpy.run_path(str(Path(__file__).parent/'package/usr/bin/questday'),run_name='qd')
    root=q['ROOT']
    q['G'].CssProvider().load_from_path(str(root/'style.css'))
    from gi.repository import GdkPixbuf
    assert GdkPixbuf.Pixbuf.new_from_file(str(root/'hero.jpg')).get_width()>500
    Model,progress=q['Model'],q['progress']
    old={'days':{'2024-02-29':[dict(t='Тест',e=2,xp=35,m=12,c=5,id=42)]},'history':[dict(t='Тест',e=2,xp=35,m=12,c=5,id=42,k='2024-02-29')]}
    m=Model(old)
    assert m.title=='' and progress(m.history)[0]==35
    monday=date(2025,12,29)
    week=monday+timedelta(days=6)
    for i in range(3):
        k=(monday+timedelta(days=i)).isoformat()
        z=q['clean'](dict(t='Тест',c=i,xp=10,e=i))
        m.days[k]=[z]
        m.done(k,z)
    a=progress(m.history,week)
    assert a[0]==125 and a[1]==2 and a[5]==60 and len(a[3])==15
    assert len(set(t['id'] for t in m.history))==4
    m.done(k,z)
    assert progress(m.history,week)[0]==75
    m.done(k,z)
    assert progress(m.history,week)==a
    nextweek=progress(m.history,week+timedelta(days=1))
    assert nextweek[0]==125 and all(n==0 for _,n,_g,_d in nextweek[4])
    m.badges = [q['clean_badge'](dict(name='Мой титул',rule=6,target=1,category=1,detail=''))]
    assert 'Мой титул' in progress(m.history,week,m.badges)[2]
    m.badges[0]['target']=2
    assert 'Мой титул' not in progress(m.history,week,m.badges)[2]
    m.badges[0].update(rule=7,query='Тест',target=4)
    assert 'Мой титул' in progress(m.history,week,m.badges)[2]
    assert progress(m.history,week,[])[2]==['Новичок']
    m.title='Мой титул'
    m.save()
    assert Path(work) in q["DATA"].parents
    restored=Model(json.loads(q['DATA'].read_text()))
    assert restored.title==m.title and restored.badges==m.badges and progress(restored.history,week)==a
    assert len(m.plan(date.today()))==3
    m.toggle()
    assert not m.plan(date.today())
    print('PASS: GTK resources, calendar, migration, XP, badges, undo, weekly rollover and persistence')
    fresh=Model(dict(days={},history=[],manual=True))
    assert not fresh.first_today() and not fresh.plan(date.today())
    fresh.game='Моя игра'
    fresh.hint='Зайти в гараж'
    first=fresh.record_start()
    assert first['xp']==5 and not fresh.record_start() and len(fresh.history)==1
    fresh.save()
    again=Model(json.loads(q['DATA'].read_text()))
    assert again.game==fresh.game and again.hint==fresh.hint
    assert again.first_today()['id']==first['id'] and not again.record_start()
    again.done(date.today().isoformat(),again.first_today())
    assert not again.history and not again.plan(date.today())
    assert again.record_start()['xp']==5
    print('PASS: first step, persistence, duplicate protection and undo')
