import fitz
from pydantic import BaseModel

from app.services.takeoff import CATALOG_VERSION, LayeredPdfSystemAnalysis, analyze_layer_names


FLAT_PDF_MESSAGE = (
    "This PDF is flattened and unsupported for automatic takeoff. Please re-export it as a layered PDF "
    "with CAD layers preserved, for example from AutoCAD or Revit using a PDF export or plot setting "
    "that keeps layer information such as Include layer information."
)


class LayeredPdfInspection(BaseModel):
    accepted: bool
    page_count: int
    layer_count: int
    sample_layers: list[str]
    system_analysis: LayeredPdfSystemAnalysis | None = None
    rejection_message: str | None = None


def inspect_layered_pdf(file_bytes: bytes) -> LayeredPdfInspection:
    try:
        document = fitz.open(stream=file_bytes, filetype="pdf")
    except Exception as exc:  # noqa: BLE001
        return LayeredPdfInspection(
            accepted=False,
            page_count=0,
            layer_count=0,
            sample_layers=[],
            system_analysis=None,
            rejection_message=f"Unable to read the PDF: {exc}",
        )

    with document:
        ocgs = document.get_ocgs() or {}
        names = sorted({ocg.get("name", "").strip() for ocg in ocgs.values() if ocg.get("name")})
        accepted = len(names) > 0
        system_analysis = (
            analyze_layer_names(names, catalog_version=CATALOG_VERSION, analysis_source="full_pdf_layers")
            if names else
            None
        )
        return LayeredPdfInspection(
            accepted=accepted,
            page_count=document.page_count,
            layer_count=len(names),
            sample_layers=names[:12],
            system_analysis=system_analysis,
            rejection_message=None if accepted else FLAT_PDF_MESSAGE,
        )
