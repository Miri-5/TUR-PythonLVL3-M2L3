# Görev 2 - İhtiyacınız olan her şeyi içe aktarın
from discord import ui, ButtonStyle

class Question:
    def __init__(self, text, answer_id, *options):
        # gizli (private) öznitelikler
        self.__text = text
        self.__answer_id = answer_id
        
        
        # options parametresi ya tek bir liste/tuple olabilir ya da birden fazla argüman.
        # Eğer tek bir liste/tuple verilmişse onu açıyoruz, aksi halde verilen tuple'ı listeye çeviriyoruz.
        if len(options) == 1 and isinstance(options[0], (list, tuple)):
            self.options = list(options[0])
        else:
            self.options = list(options)

    @property
    def text(self):
        return self.__text 
    
    # 2) Discord için dahili klavye (butonlar) oluşturan metot
    def gen_buttons(self):
        # Görev 3 - Dahili klavyeyi oluşturmak için bir metot oluşturun
        """
        Her seçenek için bir ui.Button oluşturur.
        Doğru cevabın custom_id'si 'correct_{index}', yanlışların 'wrong_{index}' olur.
        Bu butonları bir liste halinde döndürür.
        """
        buttons = []
        for index, option in enumerate(self.options):
            # İstendiği gibi tüm butonlar primary style'da oluşturuluyor.
            if index == self.__answer_id:
                btn = ui.Button(label=str(option), style=ButtonStyle.primary, custom_id=f'correct_{index}')
            else:
                btn = ui.Button(label=str(option), style=ButtonStyle.primary, custom_id=f'wrong_{index}')
            buttons.append(btn)
        return buttons

# Görev 4 - Listeyi sorularınızla doldurun
quiz_questions = [
   Question("Kediler onları kimse görmediğinde ne yapar?", 0, "Uyurlar", "Espri yazarlar"),
   Question("Kediler sevgilerini nasıl ifade ederler?", 0, "Yüksek sesle mırıldanırlar", "Sevimli fotoğraflar", "Havlar"),
   Question("Kediler hangi kitapları okumayı sever?", 3,
            "Kişisel gelişim kitapları",
            "Zaman yönetimi: Günde 18 saat nasıl uyunur",
            "Sahibinizden 5 dakika erken uymanın 101 yolu",
            "İnsan yönetimi rehberi")
]

