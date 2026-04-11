import os
import json
import glob

meta = open("./assets/img/ImageMeta.JSON", "w", encoding="utf-8")

pngList = glob.glob("./assets/img/*.png")
jpgList = glob.glob("./assets/img/*.jpg")
webpList = glob.glob("./assets/img/*.webp")

ImgList = {}

for png in pngList:
    ImgList[(png.replace("\\","/")).split("/")[-1].split(".")[0]] = png.replace("\\","/")
for jpg in jpgList:
    ImgList[(jpg.replace("\\","/")).split("/")[-1].split(".")[0]] = jpg.replace("\\","/")
for webp in webpList:
    ImgList[(webp.replace("\\","/")).split("/")[-1].split(".")[0]] = webp.replace("\\","/")

meta.write(json.dumps(ImgList))
