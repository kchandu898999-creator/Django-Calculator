import json
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.core.paginator import Paginator
from django.db.models import Q
from .models import CalculationHistory


@login_required(login_url='accounts:login')
def history_list(request):
    """
    Render and manage calculation history list with search, filter, and pagination.
    """
    query = request.GET.get('q', '').strip()
    favorite_only = request.GET.get('favorite', '') == 'true'
    calc_filter = request.GET.get('calc', '').strip()

    history_queryset = CalculationHistory.objects.filter(user=request.user)

    if query:
        history_queryset = history_queryset.filter(
            Q(expression__icontains=query) |
            Q(result__icontains=query) |
            Q(calculator_name__icontains=query)
        )
    
    if favorite_only:
        history_queryset = history_queryset.filter(is_favorite=True)
        
    if calc_filter:
        history_queryset = history_queryset.filter(calculator_name=calc_filter)

    # Get unique calculator names used in history for filtering dropdown
    available_calcs = CalculationHistory.objects.filter(user=request.user).values_list('calculator_name', flat=True).distinct()

    paginator = Paginator(history_queryset, 15)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj,
        'q': query,
        'favorite_only': favorite_only,
        'calc_filter': calc_filter,
        'available_calcs': available_calcs,
    }
    return render(request, 'history/list.html', context)


def save_calculation(request):
    """
    AJAX endpoint to save calculation history in background.
    """
    if request.method != 'POST':
        return JsonResponse({'saved': False, 'message': 'Invalid HTTP method.'}, status=405)

    if not request.user.is_authenticated:
        return JsonResponse({
            'saved': False,
            'message': 'Login to save calculation to history.'
        }, status=200)

    try:
        data = json.loads(request.body)
        calculator_name = data.get('calculator_name', 'Basic')
        expression = data.get('expression', '').strip()
        result = data.get('result', '').strip()

        if not expression or not result:
            return JsonResponse({'saved': False, 'message': 'Invalid input.'}, status=400)

        history_item = CalculationHistory.objects.create(
            user=request.user,
            calculator_name=calculator_name,
            expression=expression,
            result=result
        )
        return JsonResponse({'saved': True, 'id': history_item.id})
    except (json.JSONDecodeError, KeyError) as e:
        return JsonResponse({'saved': False, 'message': f'Error parsing JSON: {str(e)}'}, status=400)


@login_required
@require_POST
def toggle_favorite(request, pk):
    """
    Toggle is_favorite status of a CalculationHistory entry.
    """
    history_item = get_object_or_404(CalculationHistory, pk=pk, user=request.user)
    history_item.is_favorite = not history_item.is_favorite
    history_item.save()
    return JsonResponse({
        'success': True,
        'is_favorite': history_item.is_favorite,
        'message': 'Calculated saved to favorites' if history_item.is_favorite else 'Removed from favorites'
    })


@login_required
@require_POST
def delete_calculation(request, pk):
    """
    Delete a CalculationHistory entry.
    """
    history_item = get_object_or_404(CalculationHistory, pk=pk, user=request.user)
    history_item.delete()
    
    if request.headers.get('x-requested-with') == 'XMLHttpRequest' or request.headers.get('accept') == 'application/json':
        return JsonResponse({'success': True, 'message': 'Calculation history item deleted.'})
    
    return redirect('history:list')


@login_required
@require_POST
def clear_history(request):
    """
    Clear all history for the logged in user.
    """
    CalculationHistory.objects.filter(user=request.user).delete()
    
    if request.headers.get('x-requested-with') == 'XMLHttpRequest' or request.headers.get('accept') == 'application/json':
        return JsonResponse({'success': True, 'message': 'All calculation history cleared.'})
        
    return redirect('history:list')
