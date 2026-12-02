import {Link} from 'react-router-dom';
import styles from '../styles/components/LandingFooter.module.css'

function LandingFooter(){
    return(
        <footer className={styles.footer}>
            <span className={styles.brand}>ToDo-List</span>
            <nav className={styles.nav}>
                <Link to="/" className={styles.link}>Início</Link>
                <Link to="/about" className={styles.link}>Sobre</Link>
                <Link to="/tasks" className={styles.link}>Minhas tarefas</Link>
            </nav>
            <p className={styles.copyright}>
                Desenvolvido por Jeremias O. Nunes - Projeto de estudo SenacTec
            </p>
        </footer>
    )
}export {LandingFooter}