export function FooterActions() {
  return (
    <section className="actions" aria-label="Быстрые действия">
      <button
        type="button"
        className="actions__waiter"
        onClick={() => window.alert('Официант уже идет к вам')}
      >
        Позвать официанта
      </button>

      <div className="actions__socials">
        <button type="button" className="actions__social actions__social--whatsapp">
          WhatsApp
        </button>
        <button type="button" className="actions__social actions__social--instagram">
          Instagram
        </button>
      </div>
    </section>
  );
}
