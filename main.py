import discord
from discord.ext import commands
from logic import quiz_questions
from collections import defaultdict # Görev 7 - defaultdict komutunu içe aktarın
from config import token

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

# İstifadəçi -> hal-hazırda hansı sualın indeksindədir
user_responses = {}
# Görev 8 - Kullanıcı puanlarını kaydetmek için puan sözlüğünü oluşturun
user_scores = defaultdict(int)
points = defaultdict(int)

async def send_question(ctx_or_interaction, user_id):
    question = quiz_questions[user_responses[user_id]]
    buttons = question.gen_buttons()
    view = discord.ui.View()
    for button in buttons:
        view.add_item(button)

    if isinstance(ctx_or_interaction, commands.Context):
        await ctx_or_interaction.send(question.text, view=view)
    else:
        # interaction obyektləri üçün followup istifadə olunur (öncə response cavabı verildiyini fərz edirik)
        await ctx_or_interaction.followup.send(question.text, view=view)


@bot.event
async def on_ready():
    print(f'Yeni giriş: {bot.user}!')


@bot.event
async def on_interaction(interaction):
    user_id = interaction.user.id
    if user_id not in user_responses:
        await interaction.response.send_message("Lütfen !start komutunu yazarak testi başlatın")
        return

    # interaction.data içində custom_id var (logic.gen_buttons ilə yaradıldı)
    custom_id = interaction.data["custom_id"]
    if custom_id.startswith("correct"):
        await interaction.response.send_message("Doğru cevap!✅")
        # Görev 9 - Doğru cevap için kullanıcıya puan ekleyin
        user_scores[user_id] += 1
    elif custom_id.startswith("wrong"):
        await interaction.response.send_message("Yanlış cevap!❌")
    else:
        # Tanınmayan custom_id
        await interaction.response.send_message("Bilinmeyen buton.")
    
    # Görev 5 - soru sayacını ayarlayın
    user_responses[user_id] += 1
    # Görev 6 - kullanıcı tüm soruları yanıtladıysa sınav sonucuyla ilgili bir mesaj gönderin. Aksi takdirde, bir sonraki soruyu gönderin
    if user_responses[user_id] > len(quiz_questions) - 1:
        score = user_scores[user_id]
        total = len(quiz_questions)
        await interaction.followup.send(f"Sınav bitti! Puanınız: {score}/{total}")
        del user_responses[user_id]
        del points[user_id]
    else:
        # növbəti sualı göndər
        await send_question(interaction, user_id)

@bot.command()
async def start(ctx):
    '''user_id = ctx.author.id
    if user_id not in user_responses:
         # İstifadəçinin məlumatlarını silirik
        del user_responses[user_id]
        if user_id in user_scores:
            del user_scores[user_id]
        await ctx.send("✅ Test durduruldu, istediğiniz zaman !start ile yeniden başlayabilirsiniz.")
    else:
        await ctx.send("Şu anda aktif bir testiniz bulunmuyor.")
        user_responses[user_id] = 0
        user_scores[user_id] = 0  # başlanğıc puanı 0 olaraq təyin edin
        await send_question(ctx, user_id)
    else:
        await ctx.send("Zaten testi başlatmısınız — davam etmək üçün ilk sualı cavablandırın.")'''
    """
    !start komutu:
    - Eğer kullanıcı daha önce başlatmış ama bitirmemişse, tekrar !start ile
      sınavı sıfırlayıp yeniden başlatmasını sağlıyoruz (isteğe göre değiştirilebilir).
    """
    user_id = ctx.author.id
    # Eğer kullanıcı zaten testteyse, verilerini sıfırlayıp yeniden başlat
    if user_id in user_responses:
        user_responses[user_id] = 0
        points[user_id] = 0
        await ctx.send("Mevcut test sıfırlandı ve yeniden başlatıldı. İlk soruya geçiliyor...")
        await send_question(ctx, user_id)
        return

    # Yeni kullanıcı için başlat
    user_responses[user_id] = 0
    points[user_id] = 0
    await send_question(ctx, user_id)

@bot.command()
async def stop(ctx):
    """
    !stop komutu:
    - Eğer kullanıcı testte ise verilerini silerek testi durdurur.
    - Değilse uyarı verir.
    """
    user_id = ctx.author.id
    if user_id in user_responses:
        del user_responses[user_id]
        if user_id in points:
            del points[user_id]
        await ctx.send("✅ Test durduruldu. İstediğiniz zaman !start ile yeniden başlayabilirsiniz.")
    else:
        await ctx.send("Şu anda aktif bir testin yok.")

bot.run(token)

