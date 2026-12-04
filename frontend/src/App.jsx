import { useState, useEffect } from 'react';

const API = 'http://localhost:8080/note';

export default function App() {
  const [notes, setNotes] = useState([]);
  const [total, setTotal] = useState(0);
  const [title, setTitle] = useState('');
  const [desc, setDesc] = useState('');
  const [error, setError] = useState('');

  // Фильтры и пагинация
  const [sortBy, setSortBy] = useState('id');
  const [sortOrder, setSortOrder] = useState('desc');
  const [limit, setLimit] = useState(10);
  const [offset, setOffset] = useState(0);

  // Поиск по ID (get_by_id)
  const [searchId, setSearchId] = useState('');
  const [foundNote, setFoundNote] = useState(null);

  const loadNotes = async () => {
    const q = new URLSearchParams({ offset, limit, sort_by: sortBy, sort_order: sortOrder });
    const res = await fetch(`${API}?${q}`);
    if (res.ok) {
      const data = await res.json();
      setNotes(data.items || []);
      setTotal(data.total || 0);
    }
  };

  useEffect(() => {
    loadNotes();
  }, [offset, limit, sortBy, sortOrder]);

  const handleCreate = async (e) => {
    e.preventDefault();
    setError('');
    const res = await fetch(API, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ title: title.trim(), description: desc.trim() }),
    });
    if (!res.ok) {
      const err = await res.json();
      setError(Array.isArray(err.detail) ? err.detail[0].msg : err.detail);
      return;
    }
    setTitle('');
    setDesc('');
    setOffset(0);
    loadNotes();
  };

  const handleGetById = async (id) => {
    if (!id) return;
    setError('');
    const res = await fetch(`${API}/${id}`);
    if (!res.ok) {
      const err = await res.json().catch(() => ({}));
      setFoundNote(null);
      setError(err.detail || `Заметка #${id} не найдена`);
      return;
    }
    setFoundNote(await res.json());
  };

  const handleDelete = async (id) => {
    await fetch(`${API}/${id}`, { method: 'DELETE' });
    if (foundNote?.id === id) setFoundNote(null);
    loadNotes();
  };

  return (
    <div style={{ maxWidth: 550, margin: '30px auto', fontFamily: 'sans-serif' }}>
      <h2>Заметки ({total})</h2>

      {error && <div style={{ color: '#ff6b6b', marginBottom: 10 }}>{error}</div>}

      {/* Карточка результата get_by_id */}
      {foundNote && (
        <div style={{ border: '1px solid #4caf50', padding: 12, marginBottom: 15, borderRadius: 6 }}>
          <b>Найдено #{foundNote.id}: {foundNote.title}</b>
          <p style={{ margin: '5px 0' }}>{foundNote.description}</p>
          <button onClick={() => setFoundNote(null)}>Закрыть</button>
        </div>
      )}

      {/* Создание */}
      <form onSubmit={handleCreate} style={{ display: 'flex', gap: 8, marginBottom: 15 }}>
        <input placeholder="Заголовок (5-50)" minLength={5} maxLength={50} value={title} onChange={(e) => setTitle(e.target.value)} required />
        <input placeholder="Описание" maxLength={100} value={desc} onChange={(e) => setDesc(e.target.value)} />
        <button type="submit">Создать</button>
      </form>

      {/* Поиск по ID + Сортировка */}
      <div style={{ display: 'flex', gap: 8, marginBottom: 15, flexWrap: 'wrap' }}>
        <input type="number" placeholder="ID..." value={searchId} onChange={(e) => setSearchId(e.target.value)} style={{ width: 70 }} />
        <button onClick={() => handleGetById(searchId)}>Найти</button>

        <select value={sortBy} onChange={(e) => setSortBy(e.target.value)}>
          <option value="id">По ID</option>
          <option value="title">По заголовку</option>
        </select>
        <select value={sortOrder} onChange={(e) => setSortOrder(e.target.value)}>
          <option value="desc">DESC</option>
          <option value="asc">ASC</option>
        </select>
        <select value={limit} onChange={(e) => { setLimit(Number(e.target.value)); setOffset(0); }}>
          <option value={5}>5</option>
          <option value={10}>10</option>
          <option value={20}>20</option>
        </select>
      </div>

      {/* Список */}
      {notes.map((n) => (
        <div key={n.id} style={{ border: '1px solid #444', padding: 10, marginBottom: 8, borderRadius: 6, display: 'flex', justifyContent: 'space-between' }}>
          <div>
            <b>#{n.id} {n.title}</b>
            <div style={{ fontSize: 14, opacity: 0.8 }}>{n.description}</div>
          </div>
          <div style={{ display: 'flex', gap: 6, alignItems: 'center' }}>
            <button onClick={() => handleGetById(n.id)}>Инфо</button>
            <button onClick={() => handleDelete(n.id)} style={{ color: '#ff6b6b' }}>Удалить</button>
          </div>
        </div>
      ))}

      {/* Пагинация */}
      <div style={{ display: 'flex', justifyContent: 'space-between', marginTop: 15 }}>
        <button disabled={offset === 0} onClick={() => setOffset(Math.max(0, offset - limit))}>Назад</button>
        <span>{offset + 1}–{Math.min(offset + limit, total)} из {total}</span>
        <button disabled={offset + limit >= total} onClick={() => setOffset(offset + limit)}>Вперёд</button>
      </div>
    </div>
  );
}
