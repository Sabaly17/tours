from django.shortcuts import render, redirect
from .models import Excursion
from .forms import ReservationForm
from django.core.mail import send_mail

def accueil(request):
    return render(request, 'accueil.html')


def reserver(request):
    if request.method == 'POST':
        form = ReservationForm(request.POST)
        if form.is_valid():
            reservation = form.save()  # Sauvegarde et récupère l'objet

            # Envoyer l'email de confirmation
            send_mail(
                subject=f'Confirmation de réservation - {reservation.excursion.nom}',
                message=(
                    f"Bonjour {reservation.nom_client},\n\n"
                    f"Votre réservation pour {reservation.excursion.nom} le {reservation.date_reservation} "
                    f"pour {reservation.nombre_personnes} personne(s) a été enregistrée.\n\n"
                    "Merci !\nSabaly Yeeso Tours"
                ),
                from_email='contact@sabaly-yeeso.com',
                recipient_list=[reservation.email],
                fail_silently=False,
            )

            return redirect('confirmation')
    else:
        form = ReservationForm()

    return render(request, 'reservation.html', {'form': form})


def merci(request):
    return render(request, 'merci.html')

def apropos(request):
    return render(request, 'apropos.html')

def services(request):
    excursions = Excursion.objects.all()
    return render(request, 'services.html', {'excursions': excursions})

def contact(request):
    return render(request, 'contact.html')

def confirmation(request):
    return render(request, 'confirmation.html')
