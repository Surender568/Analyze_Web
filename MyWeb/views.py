from itertools import count
from django.http import HttpResponse
from django.shortcuts import render

def index (request):
    return render(request, 'index.html')

def Analyzer(request):
    djtext = request.POST.get('text', 'default')
    RemovePunc = request.POST.get('RemovePunc', 'off')
    UPPERCASE = request.POST.get('UPPERCASE', 'off')
    NewLineRemover = request.POST.get('NewLineRemover', 'off')
    ExtraSpaceRemover = request.POST.get('ExtraSpaceRemover', 'off')
    CharCount = request.POST.get('CharCount', 'off')

    if RemovePunc == 'on':
        punctuations = '''!()-[]{};:'"\,<>./?@#$%^&*_~'''
        analyzed = ""
        for i in djtext:
            if i not in punctuations:
                analyzed = analyzed+i

        params = {'purpose': 'Removed Punctuations', 'analyzed_text':analyzed}
        djtext = analyzed


    if UPPERCASE == 'on':
        analyzed = ""
        for i in djtext:
            analyzed = analyzed+i.upper()

        params = {'purpose': 'Change To Upper Case', 'analyzed_text':analyzed}
        djtext = analyzed

    if NewLineRemover == 'on':
        analyzed = ""
        for i in djtext:
            if i != '\n' and i != "\r":
                analyzed = analyzed+i

        params = {'purpose':'Removing New Lines', 'analyzed_text':analyzed}
        djtext = analyzed

    if ExtraSpaceRemover == 'on':
        analyzed = ""
        for index, i in enumerate(djtext):
            if not (djtext[index] == ' ' and djtext[index + 1] == ' '):
               analyzed = analyzed + i

        params = {'purpose': "Removing Extra Lines From Your Paragram", 'analyzed_text': analyzed}
        djtext = analyzed

    if CharCount == 'on':
        count = len(djtext)
        analyzed = f"{djtext}\n\nTotal Characters: {count}"

        params = {'purpose': 'Character Counting','analyzed_text': analyzed}
        djtext = analyzed



    if (RemovePunc != "on" and UPPERCASE != "on" and NewLineRemover !="on" and ExtraSpaceRemover != "on" and CharCount != "on"):
        return HttpResponse("<h1>Error!</h1> Maybe Invalid Request... Try Again.")

    return render(request, 'analyze.html', params)