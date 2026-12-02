import { Link } from "react-router-dom";
import { Card } from './Card';

function RouteErrorBoundary() {
    return (
        <div>
            <Card className=''>
                <h1 className=''>Algo deu errado</h1>
                <p className=''>
                    Não foi possível acessar esta rota.
                    Tente novamento mais tarde!
                </p>
                <Link to='/' className=''>Voltar para o início!</Link>
            </Card>
        </div>
    )
} export { RouteErrorBoundary }