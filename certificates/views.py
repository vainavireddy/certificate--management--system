from django.shortcuts import render, get_object_or_404
from .models import Certificate
from reportlab.pdfgen import canvas
from django.http import HttpResponse
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import black, HexColor


def verify_certificate(request):
    certificate = None
    searched = False

    if request.method == "POST":
        searched = True
        cert_id = request.POST.get("certificate_id")
        try:
            certificate = Certificate.objects.get(certificate_id=cert_id)
        except Certificate.DoesNotExist:
            certificate = None

    return render(request, "verify_certificate.html", {
        "certificate": certificate,
        "searched": searched
    })

def certificate_detail(request, cert_id):
    certificate = get_object_or_404(Certificate, certificate_id=cert_id)
    return render(request, "certificate_detail.html", {"certificate": certificate})

def download_certificate(request, cert_id):
    certificate = Certificate.objects.get(certificate_id=cert_id)

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="certificate.pdf"'

    c = canvas.Canvas(response, pagesize=A4)
    width, height = A4

    primary_color = HexColor("#2c3e50")
    accent_color = HexColor("#27ae60")

    c.setStrokeColor(primary_color)
    c.setLineWidth(3)
    c.rect(30, 30, width - 60, height - 60)

    c.setFont("Helvetica-Bold", 28)
    c.setFillColor(primary_color)
    c.drawCentredString(width / 2, height - 120, "Certificate of Completion")

    c.setLineWidth(2)
    c.setStrokeColor(accent_color)
    c.line(150, height - 140, width - 150, height - 140)

    c.setFont("Helvetica", 14)
    c.setFillColor(black)
    c.drawCentredString(width / 2, height - 200, "This is to certify that")

    c.setFont("Helvetica-Bold", 20)
    c.drawCentredString(width / 2, height - 240, certificate.student.name)

    c.setFont("Helvetica", 14)
    c.drawCentredString(width / 2, height - 280, "has successfully completed the course")

    c.setFont("Helvetica-Bold", 18)
    c.drawCentredString(width / 2, height - 320, certificate.course.name)

    c.setFont("Helvetica", 12)
    c.drawString(80, height - 400, f"Issue Date: {certificate.issue_date}")
    c.drawString(80, height - 430, f"Certificate ID: {certificate.certificate_id}")

    c.line(width - 250, 180, width - 80, 180)
    c.drawString(width - 220, 160, "Authorized Signature")

    c.setFont("Helvetica-Oblique", 9)
    c.drawCentredString(
        width / 2,
        80,
        "Verify this certificate at: http://127.0.0.1:8000/verify/"
    )

    c.showPage()
    c.save()

    return response

