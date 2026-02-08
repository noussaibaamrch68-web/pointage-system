from django.core.management.base import BaseCommand
from employees.models import Employes, Services
import pandas as pd


def clean_decimal(value):
    if value is None or pd.isna(value):
        return None

    value = str(value).strip()

    # ignorer textes non numériques
    if not any(char.isdigit() for char in value):
        return None

    value = (
        value.replace("د.ج", "")
        .replace(",", "")
        .replace(" ", "")
    )

    try:
        return float(value)
    except ValueError:
        return None


class Command(BaseCommand):

    def add_arguments(self, parser):
        parser.add_argument("file_path", type=str)

    def handle(self, *args, **kwargs):
        file_path = kwargs["file_path"]

        df = pd.read_excel(file_path)

        # Nettoyage des noms de colonnes
        df.columns = (
            df.columns.astype(str)
            .str.strip()
            .str.replace("\t", "", regex=False)
        )

        for index, row in df.iterrows():

            full_name = str(row.get("الاسم و اللقب", "")).strip()
            name_parts = full_name.split()

            prenom_ar = name_parts[0] if len(name_parts) > 0 else ""
            nom_ar = " ".join(name_parts[1:]) if len(name_parts) > 1 else ""

            service_name = str(row.get("المصلحة", "")).strip()
            service, _ = Services.objects.get_or_create(
                nom_service=service_name
            )

            reside_value = str(row.get("الإقامة", "")).strip()
            reside = True if reside_value == "ساكن" else False

            # ---- Gestion date de naissance (année OU date) ----
            naissance = row.get("تاريخ الميلاد")
            date_naissance = None
            annee_naissance = None

            if pd.notna(naissance):
                # année seule
                if isinstance(naissance, (int, float)) and naissance > 1900:
                    annee_naissance = int(naissance)
                else:
                    naissance_dt = pd.to_datetime(naissance, errors="coerce")
                    if pd.notna(naissance_dt):
                        date_naissance = naissance_dt.date()

            # ---- Date d'embauche ----
            date_embauche = None
            embauche = pd.to_datetime(row.get("تاريخ التوظيف"), errors="coerce")
            if pd.notna(embauche):
                date_embauche = embauche.date()

            Employes.objects.create(
                matricule=str(row.get("رقم الملف")),
                prenom_ar=prenom_ar,
                nom_ar=nom_ar,
                poste=str(row.get("المهنة")),
                date_naissance=date_naissance,
                annee_naissance=annee_naissance,
                date_embauche=date_embauche,
                num_compte_bancaire=str(row.get("RIP")),
                salaire_base=clean_decimal(row.get("Base")),
                primes=clean_decimal(row.get("1.5%")),
                reside=reside,
                service=service,
            )

        self.stdout.write(
            self.style.SUCCESS("✅ Import des employés terminé avec succès")
        )
