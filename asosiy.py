

# from aiogram import Bot, Dispatcher
# from aiogram.utils import executor
# from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton,  Message, CallbackQuery   


# TOKEN = "8477276498:AAELgCJuDsgOhheYGhoqE8qOLWXpdmHqcX0"

# bot = Bot(token=TOKEN)
# dp = Dispatcher(bot)
# @dp.message_handler(commands=("start"))
# async def start(message:Message):
#     keyabord = InlineKeyboardMarkup(inline_keyboard=
#                                     [
#                                         [
#                                         InlineKeyboardButton(text="royxat",callback_data="royxat")   ,
#                                         InlineKeyboardButton(text="royxat",callback_data="royxat2") ,  
#                                         ],
                                        

#                                         ])
#     await message.answer('Assalomu aleykum',reply_markup=keyabord)



# @dp.callback_query_handler(text="royxat")
# async def royxat(call:CallbackQuery):
#     await call.answer()
#     await bot.send_photo(chat_id=call.from_user.id,photo="AgACAgIAAxkBAAIFpGj3V0G8zw0nay_ktwIiFpINAq-yAAL5-jEbdHq4Swv14-yotJQyAQADAgADcwADNgQ",caption="asdasdasdqweasdaw")
#     await call.message.answer(text='birnimalar????????')

# @dp.callback_query_handler(text="royxat2")
# async def royxat(call:CallbackQuery):
#     await call.answer(show_alert=False,text="bosildi")
#     await call.message.answer(text='birnimalar222222')

# @dp.message_handler(content_types='photo')
# async def echo(message:Message):
#     print(message.photo[0].file_id)
#     await message.answer(message.photo)



# if __name__  == "__main__":
#     executor.start_polling(dp)


































