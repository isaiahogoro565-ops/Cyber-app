from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.label import Label
import sqlite3
conn=sqlite3.connect('sales.db'); cur=conn.cursor()
cur.execute('CREATE TABLE IF NOT EXISTS sales(id INTEGER PRIMARY KEY,service TEXT,amount INT)'); conn.commit()
class Cyber(App):
 def build(self):
  box=BoxLayout(orientation='vertical',padding=20,spacing=10)
  self.service=TextInput(hint_text='Service e.g Printing')
  self.amount=TextInput(hint_text='Amount e.g 5000',input_filter='int')
  self.out=Label(text='Isaiah Cyber')
  b1=Button(text='Add Sale'); b1.bind(on_press=self.add)
  b2=Button(text='See Sales + Total'); b2.bind(on_press=self.see)
  for w in [self.service,self.amount,b1,b2,self.out]: box.add_widget(w)
  return box
 def add(self,x):
  if self.service.text and self.amount.text:
   cur.execute('INSERT INTO sales(service,amount) VALUES(?,?)',(self.service.text,int(self.amount.text))); conn.commit()
   self.out.text='Saved!'; self.service.text=''; self.amount.text=''
 def see(self,x):
  cur.execute('SELECT service,amount FROM sales'); rows=cur.fetchall()
  total=sum(r[1] for r in rows)
  self.out.text='\n'.join(f'{s} - {a}' for s,a in rows)+f'\nTOTAL: {total}'
Cyber().run()
