import requests
import os


def search_internet(query):

    url = "https://duckduckgo.com/?q=" + query

    return "Cari di internet: " + url


def calculator(expr):

    try:
        return str(eval(expr))
    except:
        return "Error"


def read_file(path):

    try:
        with open(path,"r") as f:
            return f.read()
    except:
        return "File tidak ditemukan"


def write_file(path,text):

    with open(path,"w") as f:
        f.write(text)

    return "File dibuat"