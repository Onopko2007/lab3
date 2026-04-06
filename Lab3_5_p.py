import wx
import re
class StringFormatter:
    def __init__(self, string):
        self.string = string
    def remove_short_words(self, n):
        self.string = " ".join([word for word in self.string.split() if len(word) >= n])
    def replace_digits(self):
        self.string = re.sub(r'\d', '*', self.string)
    def insert_spaces(self):
        self.string = " ".join(list(self.string.replace(" ", "")))
    def sort_by_length(self):
        self.string = " ".join(sorted(self.string.split(), key=len))
    def sort_lexicographically(self):
        self.string = " ".join(sorted(self.string.split()))
class FormatterFrame(wx.Frame):
    def __init__(self, parent, title):
        super(FormatterFrame, self).__init__(parent, title=title, size=(450, 450))
        self.init_ui()
    def init_ui(self):
        panel = wx.Panel(self)
        vbox = wx.BoxSizer(wx.VERTICAL)

        vbox.Add(wx.StaticText(panel, label="Строка:"), 0, wx.LEFT | wx.TOP, 10)
        self.input_text = wx.TextCtrl(panel, value="your password  Williams30112006 is not safe")
        vbox.Add(self.input_text, 0, wx.EXPAND | wx.LEFT | wx.RIGHT | wx.BOTTOM, 10)
        hbox_remove = wx.BoxSizer(wx.HORIZONTAL)

        self.check_remove = wx.CheckBox(panel, label="Удалить слова размером меньше ")
        self.spin_n = wx.SpinCtrl(panel, value='5', min=1, max=20)
        hbox_remove.Add(self.check_remove, 0, wx.ALIGN_CENTER_VERTICAL)
        hbox_remove.Add(self.spin_n, 0, wx.LEFT, 5)
        hbox_remove.Add(wx.StaticText(panel, label=" букв"), 0, wx.ALIGN_CENTER_VERTICAL | wx.LEFT, 5)
        vbox.Add(hbox_remove, 0, wx.LEFT | wx.BOTTOM, 10)

        self.check_replace = wx.CheckBox(panel, label="Заменить все цифры на *")
        vbox.Add(self.check_replace, 0, wx.LEFT | wx.BOTTOM, 10)

        self.check_spaces = wx.CheckBox(panel, label="Вставить по пробелу между всеми символами")
        vbox.Add(self.check_spaces, 0, wx.LEFT | wx.BOTTOM, 10)

        self.check_sort = wx.CheckBox(panel, label="Сортировать слова в строке")
        vbox.Add(self.check_sort, 0, wx.LEFT | wx.BOTTOM, 10)

        self.rb_len = wx.RadioButton(panel, label="По размеру", style=wx.RB_GROUP)
        self.rb_lex = wx.RadioButton(panel, label="Лексикографически")
        self.rb_lex.SetValue(True) 
        
        vbox.Add(self.rb_len, 0, wx.LEFT | wx.BOTTOM, 30)
        vbox.Add(self.rb_lex, 0, wx.LEFT | wx.BOTTOM, 30)

        btn_format = wx.Button(panel, label="Форматировать", size=(-1, 35))
        btn_format.Bind(wx.EVT_BUTTON, self.on_format)
        vbox.Add(btn_format, 0, wx.EXPAND | wx.LEFT | wx.RIGHT | wx.BOTTOM, 10)

        vbox.Add(wx.StaticText(panel, label="Результат:"), 0, wx.LEFT, 10)
        self.output_text = wx.TextCtrl(panel, style=wx.TE_READONLY)
        vbox.Add(self.output_text, 0, wx.EXPAND | wx.LEFT | wx.RIGHT | wx.BOTTOM, 10)

        panel.SetSizer(vbox)

    def on_format(self, event):
        text = self.input_text.GetValue()
        formatter = StringFormatter(text)

        # Цепочка операций в зависимости от галочек
        if self.check_remove.GetValue():
            formatter.remove_short_words(self.spin_n.GetValue())
        
        if self.check_replace.GetValue():
            formatter.replace_digits()
        
        if self.check_sort.GetValue():
            if self.rb_len.GetValue():
                formatter.sort_by_length()
            else:
                formatter.sort_lexicographically()

        if self.check_spaces.GetValue():
            formatter.insert_spaces()

        self.output_text.SetValue(formatter.string)

def run_task_5():
    app = wx.App(False)
    frame = FormatterFrame(None, "StringFormatter Demo")
    frame.Show(True)
    app.MainLoop()

if __name__ == "__main__":
    run_task_5()
