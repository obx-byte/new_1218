from django.urls import path

from Shopfloor.views.Operator.Camera.inspection import (
    ProcessCheck,
    camera_data,
    camera_live,
    camera_report_view,
    camera_save,
    cameraInspectionView,
    capture_image,
    submissionView,
    camera_screen,
    packing_review,
    get_image,
    camera_part_list,
    export_excel
)

urlpatterns = [
    path("camera_inspection/", cameraInspectionView, name="camera_inspection"),
    path("camera_submission/", submissionView, name="camera_submission"),
    path("process_check/", ProcessCheck, name="camera_process_check"),
    path("report/<uuid:part_id>", camera_report_view, name="camera_report_view"),
    path("camera/data", camera_data, name="camera_data"),
    path("camera/live/", camera_live, name="camera_live"),
    path("camera/capture/", capture_image, name="camera_capture"),
    path("camera/save/", camera_save, name="camera_save"),
    path("camera/",camera_screen,name="camera_home"),
    path("packing/",packing_review,name="packing"),
    path("cam_image/", get_image, name="db_image"),
    #Its Is used For Export Excel Files 
    path("export-excel/", export_excel, name="export_excel"),
    path("Mpilist/",camera_part_list,name="part_list")

    
]
