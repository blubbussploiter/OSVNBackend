import base64
import io
import json
import mimetypes

from discord.ext import commands
import discord
import requests
import random

bot = commands.Bot(command_prefix='/', intents=discord.Intents.all())

def download(f):
    content = requests.get(f, stream=True)
    total = io.BytesIO()

    for chunk in content.iter_content(chunk_size=1024):
        total.write(chunk)

    total.seek(0)
    return total

def downloadfile(url, fpath):
    file = download(url)
    f = open(fpath, "wb")
    f.write(file.read())
    f.close()
    file.seek(0)

@bot.command()
async def version(ctx):
    if str(ctx.channel) == "staff-chat" or str(ctx.channel) == "medium-clarence-staff-chat":
        await ctx.send("Bot version: 1.2.0, RenderService Version: 3.2, GameDeliveryService version: 2.1, WebserverVersion:3.8")
    else:
        await ctx.send("Access denied.")
    return

@bot.command()
async def generate_key(ctx):
    if str(ctx.channel) == "staff-chat" or str(ctx.channel) == "medium-clarence-staff-chat":
         g = requests.post("http://10.0.1.3:20891/makeKey", data="c__29__10__20__19").text
         await ctx.send(f"Generated key, {g}")
    else:
        await ctx.send("Access denied.")
    return

def write_mesh_info(id):
    f = open(f"D:\\07Catalog\\mesh\\{id}.txt", "w")
    f.write(json.dumps({"mesh":f"D:\\07Catalog\\mesh\\{id}.mesh","id":id}))
    f.close()

def write_decal_info(id):
    f = open(f"D:\\07Catalog\\decals\\{id}.txt", "w")
    f.write(json.dumps({"decal":f"D:\\07Catalog\\decals\\{id}.png","id":id}))
    f.close()

def write_hat_info(id, rbxm, price, desc, name, creator, offsale):
    f = open(f"D:\\07Catalog\\hats\\{name}.txt", "w")
    f.write(json.dumps({"id":id,"name":name,"desc":desc,"owner":creator,"price":price,"rbxm":f"{name}.rbxm","thumb":"cool.png"}))
    f.close()

def write_face_info(id, name, desc, price, creator):
    f = open(f"D:\\07Catalog\\face\\{name}.txt", "w")
    f.write(json.dumps({"face":f"D:\\07Catalog\\face\\{name}.png", "name":name, "desc":desc, "price":price,"owner":creator,"id":id}))
    f.close()

def write_shirt_info(id, name, desc, price, creator):
    f = open(f"D:\\07Catalog\\shirts\\{name}.txt", "w")
    f.write(json.dumps({"shirt":f"D:\\07Catalog\\shirts\\{name}.png", "name":name, "desc":desc, "price":price,"owner":creator,"id":id}))
    f.close()

@bot.command(brief="upload a hat",
             help = """usage: "upload_hat <hat_rbxm> <hat_thumbnail> <hat_price> <hat_desc> <hat_name> <hat_creator_username>" returns url of mesh. """)
async def upload_hat(ctx, price, desc, name, creator, offsale):
    if str(ctx.channel) == "staff-chat" or str(ctx.channel) == "medium-clarence-staff-chat":
        if ctx.message.attachments:
            rbxm = ctx.message.attachments[0].url
            thumbn = ctx.message.attachments[1].url
            inf = requests.get(rbxm).text
            if "Hat" in inf:
                if mimetypes.guess_type(thumbn)[0] == "image/png":
                    id = random.randrange(255,2883)
                    exists = requests.get(f"http://10.0.1.5:18273/exists/{id}").text
                    if(bool(exists)):
                        id = random.randrange(id,2883)
                    r = name.lower().replace(" ", "")
                    p = f"D:\\07Catalog\\hats\\{name}.rbxm"
                    t = f"D:\\07Catalog\\hats\\{r}.png"
                    downloadfile(rbxm, p)
                    downloadfile(thumbn, t)
                    write_hat_info(id, p, price, desc, name, creator, offsale)
                    await ctx.message.reply(f"Your hats's id is {id}, see it here: https://osvn.xyz/item.aspx?id={id}")

            else:
                await ctx.message.reply("Not a valid .rbxm file.")
                return
        else:
            await ctx.message.reply("No attached files.")
            return
    else:
        await ctx.message.reply("Access denied!")
        return
    return

@bot.command(brief="upload a .mesh file",
             help = """usage: "upload_mesh <attachment>" returns url of mesh. """)
async def upload_mesh(ctx):
    if str(ctx.channel) == "staff-chat" or str(ctx.channel) == "medium-clarence-staff-chat":
        if ctx.message.attachments:
            url = ctx.message.attachments[0].url
            inf = requests.get(url).text
            if "version 1.00" in inf:
                id = random.randrange(255,2883)
                exists = requests.get(f"http://10.0.1.5:18273/exists/{id}").text
                if(bool(exists)):
                    id = random.randrange(id,2883)
                downloadfile(url, f"D:\\07Catalog\\mesh\\{id}.mesh")
                write_mesh_info(id)
                await ctx.message.reply(f"Your mesh's id is {id}, see it here: https://osvn.xyz/content.aspx?assetid={id}")
            else:
                await ctx.message.reply("Not a mesh file.")
                return
        else:
            await ctx.message.reply("No attached mesh.")
            return
    else:
        await ctx.message.reply("Access denied!")
        return
    return

@bot.command(brief="upload a face (must be png)",
             help = """usage: "upload_face <attachment> <name> <desc> <price> <creator_username>" returns url of image. """)
async def upload_face(ctx,name,desc,price,creator):
    if str(ctx.channel) == "staff-chat" or str(ctx.channel) == "medium-clarence-staff-chat":
        if ctx.message.attachments:
            url = ctx.message.attachments[0].url
            if mimetypes.guess_type(url)[0] == "image/png":
                id = random.randrange(255,2883)
                exists = requests.get(f"http://10.0.1.5:18273/exists/{id}").text
                if(bool(exists)):
                    id = random.randrange(id,2883)
                downloadfile(url, f"D:\\07Catalog\\face\\{name}.png")
                write_face_info(id, name, desc, price, creator)
                await ctx.message.reply(f"Your decal's id is {id}, see it here: https://osvn.xyz/item.aspx?id={id}")
            else:
                await ctx.message.reply("Not a png file.")
                return
        else:
            await ctx.message.reply("No attached image.")
            return
    else:
        await ctx.message.reply("Access denied!")
        return
    return

@bot.command(brief="upload a decal (must be png)",
             help = """usage: "upload_decal <attachment>" returns url of image. """)
async def upload_decal(ctx):
    if str(ctx.channel) == "staff-chat" or str(ctx.channel) == "medium-clarence-staff-chat":
        if ctx.message.attachments:
            url = ctx.message.attachments[0].url
            if mimetypes.guess_type(url)[0] == "image/png":
                id = random.randrange(255,2883)
                exists = requests.get(f"http://10.0.1.5:18273/exists/{id}").text
                if(bool(exists)):
                    id = random.randrange(id,2883)
                downloadfile(url, f"D:\\07Catalog\\decals\\{id}.png")
                write_decal_info(id)
                await ctx.message.reply(f"Your decal's id is {id}, see it here: https://osvn.xyz/content.aspx?assetid={id}")
            else:
                await ctx.message.reply("Not a png file.")
                return
        else:
            await ctx.message.reply("No attached image.")
            return
    else:
        await ctx.message.reply("Access denied!")
        return
    return

@bot.command(brief="upload a shirt (must be png)",
             help = """usage: "upload_shirt <attachment> <name> <desc> <price> <owner>" returns url of image. """)
async def upload_shirt(ctx, name, desc, price, creator):
    if str(ctx.channel) == "staff-chat" or str(ctx.channel) == "medium-clarence-staff-chat":
        if ctx.message.attachments:
            url = ctx.message.attachments[0].url
            if mimetypes.guess_type(url)[0] == "image/png":
                id = random.randrange(255,288345)
                exists = requests.get(f"http://10.0.1.5:18273/exists/{id}").text
                if(bool(exists)):
                    id = random.randrange(id,288345)
                downloadfile(url, f"D:\\07Catalog\\shirts\\{name}.png")
                write_shirt_info(id, name, desc, price, creator)
                await ctx.message.reply("Waiting for thumbnail..")
                requests.post("http://10.0.1.6:2923/fetchRender/",json={"type":3,"id":int(id),"override":False})
                await ctx.message.reply(f"Your shirt's id is {id}, see it here: https://osvn.xyz/item.aspx?id={id}")
            else:
                await ctx.message.reply("Not a png file.")
                return
        else:
            await ctx.message.reply("No attached image.")
            return
    else:
        await ctx.message.reply("Access denied!")
        return
    return

bot.run("hookkey")
