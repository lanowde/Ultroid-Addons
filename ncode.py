# Ultroid - UserBot
# Copyright (C) 2021-2022 TeamUltroid
#
# This file is a part of < https://github.com/TeamUltroid/Ultroid/ >
# PLease read the GNU Affero General Public License in
# <https://www.github.com/TeamUltroid/Ultroid/blob/main/LICENSE/>.

"""
✘ Commands Available -

• `{i}ncode <file>`
   Use - Paste the contents of file and send as pic.
"""

import pygments
from pygments.formatters import ImageFormatter
from pygments.lexers import Python3Lexer

from . import asyncread, LOGS, ultroid_cmd, check_filename, osremove


@ultroid_cmd(pattern="ncode$")
async def coder_print(event):
    path = None
    my = await event.eor("`Processing...`")
    if not event.reply_to_msg_id:
        return await my.edit("`Reply to a file or message!`", time=5)
    msg = await event.get_reply_message()
    if msg.document:
        path = await event.client.download_media(msg)
        try:
            txt = await asyncread(path)
        except Exception as exc:
            LOGS.exception(exc)
            osremove(path)
            return await my.edit("Invalid File...")
    else:
        txt = msg.text

    filepath = check_filename("ncode-result.png")
    pygments.highlight(
        txt,
        Python3Lexer(),
        ImageFormatter(line_numbers=True),
        filepath,
    )
    try:
        await event.client.send_file(
            event.chat_id, filepath, force_document=True, reply_to=event.reply_to_msg_id
        )
        await my.delete()
    except Exception as exc:
        LOGS.exception(exc)
        await my.edit(exc)
    finally:
        osremove(filepath, path)
