import flet as ft

def main(page_Banana: ft.Page):
    #page_(ชื่ออะไรก็ได้ ไม่ต้องเขียน Banana ตามเน้อ)
    page_Banana.title = "Main_App python" #ชื่อเว็ปเขียนอะไรก็ได้
    page_Banana.vertical_alignment = ft.MainAxisAlignment.CENTER 
    #ใน Flet มีไว้ __จัดให้คอนโทรล (widget) ในหน้าจออยู่กึ่งกลางในแนวดิagonal (vertical direction)__ หรือพูดง่ายๆ คือ "จัดให้อยู่ตรงกลางบน-ล่าง"
    # ใช้ทำอะไรบ้าง: 1.เมื่อคุณใส่ปุ่มหรือข้อความลงในหน้าเว็บ/แอป Flet คอนโทรลเหล่านั้นจะถูกจัดเรียงตามแกนหลัก 2.การตั้งค่า `vertical_alignment` ไว้ที่ `CENTER` จะทำให้คอนโทรลทั้งหมด __กดกลางของหน้าจo ทั้งแนวดิagonal__

    page_Banana.window.height = 500
    page_Banana.window.width = 300

    #ส่วนของ Background แค่เปลี่ยนชื่อสีพอ ที่เหลือไม่ต้องเปลี่ยน
    page_Banana.bgcolor = ft.Colors.BLACK
    page_Banana.add(ft.Text())
    result = ft.Text()

    def search(e):
        result.value = f'Search {e.control.value}'
        page_Banana.update()

    search_box = ft.TextField(
        label='Search...', 
        prefix_icon=ft.Icons.SEARCH,
        on_submit=search,
    )

    page_Banana.add(search_box, result)
    
    def click_click():
        #ถ้า printTerminal จะปรากฎสิ่งที่เราพิมพ์ เพราะงั้นให้ใส่ Pass เพื่อจะได้ไม่ต้อง Output ออกมาให้รก Terminal
        # print('lalala pipipi') 
        pass
    clickMe = ft.FilledButton('lalala pipipi', on_click=click_click)
    page_Banana.add(clickMe)

if __name__=='__main__':
    ft.run(main)
