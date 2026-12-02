const PREFIXO = 'todolist:mock:'
function chaveDe(colecao) {
    return `${PREFIXO}${colecao}`
}
//modifiquei abaixo, porque não estava autenticando usuario
// async function verifyCredentials(email, password) {
//  await delay(400)
//  const user = getAll().find(
//    (item) => item.email.toLowerCase() === email.toLowerCase() && item.password === password,
//  )
//  return user ?? null}
//
function readCollection(colecao, fixture) {
  const chave = chaveDe(colecao)
  const bruto = localStorage.getItem(chave)
 
  if (bruto === null) {
    const semeada = Array.isArray(fixture) ? [...fixture] : fixture
    localStorage.setItem(chave, JSON.stringify(semeada))
    return semeada
  }
 
  const dados = JSON.parse(bruto)
  return Array.isArray(dados) ? dados : fixture
}
//termino da modificação//
 
function writeCollection(colecao, dados) {
    localStorage.setItem(chaveDe(colecao), JSON.stringify(dados))
}
function delay(ms) {
    return new Promise((resolve) => setTimeout(resolve, ms))
}
function generateId(prefix) {
    return `${prefix}-${Date.now()}-${Math.random().toString(36).slice(2, 9)}`
}
export { readCollection, writeCollection, delay, generateId }
 