# Written by dot arc (@moiusrname)

"""
✘ Commands Available -

• `{i}voice`
    Get Audio files as Voice!
"""

from pathlib import Path
from shlex import quote

from . import LOGS, bash, check_filename, mediainfo, osremove, ultroid_cmd


@ultroid_cmd(pattern="voice$")
async def tg_voice(e):
    reply = await e.get_reply_message()
    if not (reply and reply.media and mediainfo(reply.media) == "audio"):
        return await e.eor("`Reply to Audio file...`", time=5)

    eris = await e.eor("›› __Converting to Voice..__")
    try:
        dl = await e.client.fast_downloader(
            reply.document,
            show_progress=True,
            event=eris,
        )
        dl_path = dl[0].name
        opus_path = check_filename(Path(dl_path).with_suffix(".opus"))
        cmd = f"ffmpeg -hide_banner -loglevel error -i {quote(dl_path)} -c:a libopus -b:a 100k -vbr on -compression_level 9 -application audio {quote(opus_path)} -y"
        await bash(cmd)
        tgfile, _ = await e.client.fast_uploader(
            opus_path,
            event=eris,
            show_progress=True,
        )
        osremove(dl_path, opus_path)
        caption = f"`{Path(opus_path).name}`"
        await e.client.send_file(
            e.chat_id,
            tgfile,
            voice_note=True,
            caption=caption,
            silent=e.reply_to,
            reply_to=e.reply_to_msg_id or e.id,
        )
        await eris.try_delete()
    except Exception as exc:
        LOGS.exception(exc)
        await eris.edit(f"**Error while Converting to Voice:** \n`{exc}`")
