from rest_framework.routers import DefaultRouter
from .views import SubjectViewSet, GroupViewSet, GradeViewSet

router = DefaultRouter()
router.register('subjects', SubjectViewSet, basename='subject')
router.register('groups', GroupViewSet, basename='group')
router.register('grades', GradeViewSet, basename='grade')

urlpatterns = router.urls