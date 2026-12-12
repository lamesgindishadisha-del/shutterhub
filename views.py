from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q
from django.contrib import messages
from .models import GearCategory, Equipment
from .forms import RentalBookingForm

def catalog_view(request):
    equipment_list = Equipment.objects.select_related('category').order_by('-created_at')
    categories = GearCategory.objects.all()

    # Read filter inputs from the URL query string
    query = request.GET.get('q', '').strip()
    category_slug = request.GET.get('category', '').strip()
    location = request.GET.get('location', '').strip()
    max_price = request.GET.get('max_price', '').strip()
    only_available = request.GET.get('available', '')

    if query:
        equipment_list = equipment_list.filter(
            Q(name__icontains=query) |
            Q(brand__icontains=query) |
            Q(key_specs__icontains=query) |
            Q(description__icontains=query)
        )
    if category_slug:
        equipment_list = equipment_list.filter(category__slug=category_slug)
    if location:
        equipment_list = equipment_list.filter(pickup_location__icontains=location)
    if max_price:
        try:
            equipment_list = equipment_list.filter(daily_rate__lte=float(max_price))
        except ValueError:
            pass
    if only_available == '1':
        equipment_list = equipment_list.filter(status='available')

    context = {
        'equipment_list': equipment_list,
        'categories': categories,
        'selected_category': category_slug,
        'query': query,
        'location': location,
        'max_price': max_price,
        'only_available': only_available,
    }
    return render(request, 'rentals/catalog.html', context)

def equipment_detail(request, pk):
    gear = get_object_or_404(Equipment, pk=pk)
    included_items = [item.strip() for item in gear.whats_included.split(',') if item.strip()]

    if request.method == 'POST':
        form = RentalBookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.equipment = gear
            booking.save()
            messages.success(
                request,
                f"Booking request submitted for {gear.brand} {gear.name}! "
                f"Estimated total: ${booking.estimated_total} ({booking.total_days} day(s))."
            )
            return redirect('rentals:equipment_detail', pk=gear.pk)
    else:
        form = RentalBookingForm()

    return render(request, 'rentals/equipment_detail.html', {
        'gear': gear,
        'included_items': included_items,
        'form': form,
    })