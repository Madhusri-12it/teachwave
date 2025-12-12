const exp = artifacts.require('Purchases')
module.exports = (depl)=>{
    depl.deploy(exp)
}