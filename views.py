from django.shortcuts import render


def base_layout_demo(request):
    """
    Renders the base layout directly (with its default content block)
    to demonstrate the header navigation menu and footer.
    """
    return render(request, "layout.html")
