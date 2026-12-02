import {Card} from './Card';
import styles from '../styles/components/LandingFeatures.module.css';
const FUNCIONALIDADES = [
    {título: "Gerencie suas tarefas",
     descrição: "Crie, Edite e Conclua suas Tarefas com poucos cliques"
    },
    {título: "Prioridade e prazo",
     descrição: "Organize suas tarefas por critérios e datas"
    },
    {título: "Busque por filtros",
     descrição: "Acompanhe de perto a evolução de suas tarefas"
    },
    {título: "Analytics de produtividade",
     descrição: "Acompanhe quantas tarefas você conclui, sua taxa de conclusão"
    }
]

function LandingFeatures() {
    return(
        <section id="funcionalidades" className={styles.LandingSection}>
            <h2 className={styles.title}>
                Tudo que você precisa para manter o seu ritmo organizado
            </h2>
            <div className={styles.LandingGrade}>
                {FUNCIONALIDADES.map(({título, descrição}) => {
                    return(
                        <Card key={título} className={styles.item}>
                            <h2 className={styles.itemTitle}>{título}</h2>
                            <p className={styles.itemDescription}>{descrição}</p>
                        </Card>
                    )
                })}  
            </div>
        </section>      
        )}export {LandingFeatures}