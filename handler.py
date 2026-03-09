from aiogram.filters import CommandStart, Command
from aiogram import Router, F
from aiogram.types import Message
from russiannames.parser import NamesParser

router = Router()
parser = NamesParser()

#Проверка:
print('Проверка базы данных')
try:
    test_result = parser.parse('Иванов Иван')
    print(f"Тестовый запрос: {test_result}")
except Exception as e:
    print(f"Ошибка при инициализации: {e}")

@router.message(CommandStart())
async def command_start(message: Message):
    user_name = message.from_user.first_name
    await message.answer(f'Привет, {user_name}, этот бот принимает в качестве сообщений ФИО в кириллице и отдаёт ФИО на латинице в соответствии с Приказом МИД России от 12.02.2020 № 2113')


def is_valid_fio_with_dict(fio):
    try:
        result = parser.parse(fio)
        return result.get('parsed', False)
    except:
        return False

translit_dict = {
        'а': 'a',
        'б': 'b', 
        'в': 'v',
        'г': 'g',
        'д': 'd',
        'е': 'e',
        'ё': 'e',      
        'ж': 'zh',
        'з': 'z',
        'и': 'i',
        'й': 'y',
        'к': 'k',
        'л': 'l',
        'м': 'm',
        'н': 'n',
        'о': 'o',
        'п': 'p',
        'р': 'r',
        'с': 's',
        'т': 't',
        'у': 'u',
        'ф': 'f',
        'х': 'kh',
        'ц': 'ts',
        'ч': 'ch',
        'ш': 'sh',
        'щ': 'shch',
        'ъ': '',   
        'ы': 'y',
        'ь': '',    
        'э': 'e',
        'ю': 'yu',
        'я': 'ya',
        'А': 'A',
        'Б': 'B',
        'В': 'V',
        'Г': 'G',
        'Д': 'D',
        'Е': 'E',
        'Ё': 'E',  
        'Ж': 'Zh',
        'З': 'Z',
        'И': 'I',
        'Й': 'Y',
        'К': 'K',
        'Л': 'L',
        'М': 'M',
        'Н': 'N',
        'О': 'O',
        'П': 'P',
        'Р': 'R',
        'С': 'S',
        'Т': 'T',
        'У': 'U',
        'Ф': 'F',
        'Х': 'Kh',
        'Ц': 'Ts',
        'Ч': 'Ch',
        'Ш': 'Sh',
        'Щ': 'Shch',
        'Ъ': '', 
        'Ы': 'Y',
        'Ь': '',
        'Э': 'E',
        'Ю': 'Yu',
        'Я': 'Ya',
        }

def transliterate(text):
    result = ''
    for char in text:
        if char in translit_dict:
            result += translit_dict[char]
        else:
            result += char
    return result        

@router.message(F.text)
async def command_translit(message: Message):
    fio = message.text.strip()
    if is_valid_fio_with_dict(fio):
        result = transliterate(fio)
        await message.answer(result)
    else:
        result = transliterate(fio)
        await message.answer(f'Имени {fio} нет в справочнике\nТранслитерация:{result}')