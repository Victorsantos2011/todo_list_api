import { AuthenticatedLayout } from '../components/AuthenticatedLayout'
import { PublicLayout } from '../components/PublicLayout'
import { RouteErrorBoundary } from '../components/RouteErrorBoundary'
import { AnalyticsPage } from '../pages/AnalyticsPage'
import { RegisterPage } from '../pages/RegisterPage'
import { DashboardPage } from '../pages/DashboardPage'
import { LandingPage } from '../pages/LandingPage'
import { LoginPage } from '../pages/LoginPage'
import { NotFoundPage } from '../pages/NotFoundPage'
import { RecuperarSenhaPage } from '../pages/RecuperarSenhaPage'
import { TasksPage } from '../pages/TasksPage'
import { About } from '../pages/About'
import { RequireAuth } from './guards/RequireAuth'
const routeConfig = [
  {
    element: <PublicLayout />,
    errorElement: <RouteErrorBoundary />,
    children: [
      { path: '/', element: <LandingPage /> },
      { path: '/login', element: <LoginPage /> },
      { path: '/cadastro', element: <RegisterPage /> },
      { path: '/sobre', element: <About /> },
      { path: '/recuperar-senha', element: <RecuperarSenhaPage /> },
      { path: '*', element: <NotFoundPage /> },
    ],
  },
  {
    element: <RequireAuth />,
    errorElement: <RouteErrorBoundary />,
    children: [
      {
        element: <AuthenticatedLayout />,
        children: [
          { path: '/dashboard', element: <DashboardPage /> },
          { path: '/tasks', element: <TasksPage />},
          { path: '/analytics', element: <AnalyticsPage /> },
        ],
      },
    ],
  },
]

export { routeConfig }