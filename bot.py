import telebot
from telebot import types

# حط التوكن بتاعك هنا اللي هتاخده من BotFather
API_TOKEN = '8167397789:AAE6DemOo0MsdWeyhIL9Cph4i_zeQvlOM_g'

bot = telebot.TeleBot(API_TOKEN)

# عند إرسال /start
@bot.message_handler(commands=['start'])
def send_welcome(message):
    markup = types.ReplyKeyboardMarkup(row_width=2, resize_keyboard=True)
    btn1 = types.KeyboardButton('📖 القرآن الكريم')
    btn2 = types.KeyboardButton('🙏 أدعية')
    btn3 = types.KeyboardButton('✨ أذكار الصباح')
    btn4 = types.KeyboardButton('🌙 أذكار المساء')
    
    markup.add(btn1, btn2, btn3, btn4)
    bot.reply_to(message, "مرحباً بك في بوت أذكار العشر الأواخر 🌙\nاختر من القائمة بالأسفل:", reply_markup=markup)

# الرد على الزراير
@bot.message_handler(func=lambda message: True)
def handle_message(message):
    if message.text == '📖 القرآن الكريم':
        bot.reply_to(message, "قريباً: سيتم إضافة روابط المصحف كاملة بصوت أشهر القراء.")
    elif message.text == '🙏 أدعية':
        bot.reply_to(message, "اللهم إنك عفو تحب العفو فاعف عنا.")
    elif message.text == '✨ أذكار الصباح':
        bot.reply_to(message, "أذكار الصباح: (اللهم بك أصبحنا وبك أمسينا...)")
    elif message.text == '🌙 أذكار المساء':
        bot.reply_to(message, "أذكار المساء: (اللهم بك أمسينا وبك أصبحنا...)")

print("البوت شغال الآن...")
bot.infinity_polling()
