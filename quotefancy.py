# Ultroid - UserBot
# Copyright (C) 2020 TeamUltroid
#
# This file is a part of < https://github.com/TeamUltroid/Ultroid/ >
# PLease read the GNU Affero General Public License in
# <https://www.github.com/TeamUltroid/Ultroid/blob/main/LICENSE/>.

"""
✘ Commands Available

• `{i}qfancy`
    Gets random quotes from QuoteFancy.com.
"""

from telethon.errors import ChatSendMediaForbiddenError

from quotefancy import get_quote

from . import ultroid_cmd, osremove


@ultroid_cmd(pattern="qfancy$")
async def quotefancy(e):
    mes = await e.eor(get_string("com_1"))
    img = get_quote(type="img", download=True)
    try:
        await e.client.send_file(e.chat_id, img, reply_to=e.reply_to_msg_id)
        osremove(img)
        await mes.delete()
    except ChatSendMediaForbiddenError:
        quote = get_quote(type="text")
        await mes.edit(f"`{quote}`")
    except Exception as err:
        await mes.edit(f"**ERROR** - `{err}`")
