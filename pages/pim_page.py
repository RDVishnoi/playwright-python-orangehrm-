class PIMPage:
    def __init__(self, page):
        self.page = page
        self.pim_menu = "text=PIM"
        self.add_employee_btn = "text=Add Employee"
        self.employee_name_search = "input[placeholder='Type for hints...']"
        self.search_btn = "button:has-text('Search')"
        self.edit_btn = "i.bi-pencil-fill"

    def open_pim(self):
        self.page.click(self.pim_menu)

    def search_employee(self, name):
        self.page.fill(self.employee_name_search, name)
        self.page.click(self.search_btn)

    def click_add_employee(self):
        self.page.click(self.add_employee_btn)

    def click_edit(self):
        self.page.click(self.edit_btn)
