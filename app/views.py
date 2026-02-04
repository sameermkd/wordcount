from django.shortcuts import render

def home(request):
    if request.method == 'POST':
        text = request.POST['texttocount']
        if text != "":
            word = len(text.split())  # Count words by splitting the text by spaces
            i=True 
            context = {
                'word':word,
                'text':text,
                'i':i,
                'on':'active'
            }
            return render(request, 'index.html', context)
        else:
            return render(request, 'index.html', {'on':'active'})
    else:
        return render(request, 'index.html', {'on':'active'})